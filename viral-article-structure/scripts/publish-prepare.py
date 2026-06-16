#!/usr/bin/env python3
"""
publish-prepare.py

把 markdown 里的本地图片引用替换为 Cloudflare R2 公网 URL，生成发布版 markdown。

工作流：
1. 读 article.md，扫描所有图片引用（支持 ![[xx.png]] 和 ![](path)）
2. 找到 vault 里实际文件
3. 用 boto3 上传到 R2: bucket/{slug}/{filename}
4. 缓存到 .r2-uploaded.json（同 hash 不重复上传）
5. 生成 article-publish.md（同目录，文件名加 -publish 后缀）
6. 内容自动 pbcopy 到剪贴板

用法：
  python3 publish-prepare.py \
    --article /path/to/article.md \
    --slug "Codex做iOS App" \
    [--vault-root /path/to/vault] \
    [--no-copy]

环境变量（必须）：
  R2_ACCESS_KEY_ID
  R2_SECRET_ACCESS_KEY
  R2_ACCOUNT_ID
  R2_BUCKET
  R2_PUBLIC_URL_BASE       例如 https://pub-xxxxx.r2.dev
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

try:
    import boto3
    from botocore.client import Config
except ImportError:
    print(
        "[publish] ERROR: 缺少 boto3。请运行 pip install boto3",
        file=sys.stderr,
    )
    sys.exit(2)


REQUIRED_ENV = [
    "R2_ACCESS_KEY_ID",
    "R2_SECRET_ACCESS_KEY",
    "R2_ACCOUNT_ID",
    "R2_BUCKET",
    "R2_PUBLIC_URL_BASE",
]

# Obsidian 双链语法：![[xx.png]] 或 ![[xx.png|alt text]]
OBSIDIAN_IMG_RE = re.compile(
    r"!\[\[([^\]|]+\.(?:png|jpg|jpeg|gif|webp))(?:\|[^\]]*)?\]\]",
    re.IGNORECASE,
)

# 标准 markdown：![alt](path.png)
STANDARD_IMG_RE = re.compile(
    r"!\[([^\]]*)\]\(([^)]+\.(?:png|jpg|jpeg|gif|webp))\)",
    re.IGNORECASE,
)


def log(msg: str) -> None:
    print(f"[publish] {msg}", flush=True)


def check_env() -> None:
    missing = [v for v in REQUIRED_ENV if not os.environ.get(v)]
    if missing:
        log("✗ 缺少环境变量：" + ", ".join(missing))
        log("  请在 ~/.zshrc 或 ~/.bashrc 中 export，或者临时 inline")
        log("  示例：")
        log("    export R2_ACCESS_KEY_ID=your-key-id")
        log("    export R2_SECRET_ACCESS_KEY=your-secret")
        log("    export R2_ACCOUNT_ID=your-cloudflare-account-id")
        log("    export R2_BUCKET=felix-blog-images")
        log("    export R2_PUBLIC_URL_BASE=https://pub-xxxxx.r2.dev")
        sys.exit(2)


def detect_vault_root(article_path: Path) -> Path:
    """从文章路径往上找含 .obsidian 的目录。"""
    p = article_path.parent
    while p != p.parent:
        if (p / ".obsidian").exists():
            return p
        p = p.parent
    return article_path.parent


def find_image_in_vault(filename: str, vault_root: Path) -> Path | None:
    """在 vault 里搜图片，按常见 attachment 路径优先。"""
    candidates = [
        vault_root / "images",
        vault_root / "附件",
        vault_root / "assets",
        vault_root / "attachments",
    ]
    for img_dir in candidates:
        if img_dir.exists():
            for found in img_dir.rglob(filename):
                if found.is_file():
                    return found

    # 退路：整个 vault 搜（跳过 .obsidian、.git）
    for found in vault_root.rglob(filename):
        if not found.is_file():
            continue
        sp = str(found)
        if "/.obsidian/" in sp or "/.git/" in sp:
            continue
        return found
    return None


def file_hash(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def load_cache(vault_root: Path) -> dict:
    cache_file = vault_root / ".r2-uploaded.json"
    if cache_file.exists():
        try:
            return json.loads(cache_file.read_text())
        except Exception:
            return {}
    return {}


def save_cache(vault_root: Path, cache: dict) -> None:
    cache_file = vault_root / ".r2-uploaded.json"
    cache_file.write_text(
        json.dumps(cache, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


CONTENT_TYPES = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".webp": "image/webp",
}


def upload_to_r2(client, bucket: str, key: str, local_path: Path) -> None:
    ext = local_path.suffix.lower()
    content_type = CONTENT_TYPES.get(ext, "application/octet-stream")
    client.upload_file(
        Filename=str(local_path),
        Bucket=bucket,
        Key=key,
        ExtraArgs={"ContentType": content_type, "CacheControl": "public, max-age=31536000"},
    )


def main():
    parser = argparse.ArgumentParser(description="markdown 图片上传 R2 + 生成发布版")
    parser.add_argument("--article", required=True, type=Path)
    parser.add_argument("--slug", required=True, help="R2 上的子目录名（按文章主题）")
    parser.add_argument("--vault-root", type=Path, default=None)
    parser.add_argument("--no-copy", action="store_true", help="不要 pbcopy 到剪贴板")
    parser.add_argument("--dry-run", action="store_true", help="只扫描不上传")
    args = parser.parse_args()

    if not args.article.exists():
        log(f"✗ 文章不存在：{args.article}")
        sys.exit(2)

    if not args.dry_run:
        check_env()

    vault_root = args.vault_root or detect_vault_root(args.article)
    log(f"vault 根目录：{vault_root}")

    cache = load_cache(vault_root)

    article_text = args.article.read_text(encoding="utf-8")

    # 收集所有引用：(match_str, filename, alt, local_path_hint)
    items = []

    for m in OBSIDIAN_IMG_RE.finditer(article_text):
        items.append({
            "match": m.group(0),
            "filename": m.group(1).strip(),
            "alt": "",
            "rel_path": None,
        })

    for m in STANDARD_IMG_RE.finditer(article_text):
        path_part = m.group(2).strip()
        if path_part.startswith(("http://", "https://", "data:")):
            continue
        items.append({
            "match": m.group(0),
            "filename": Path(path_part).name,
            "alt": m.group(1),
            "rel_path": path_part,
        })

    log(f"发现 {len(items)} 个本地图片引用")
    if not items:
        log("没有需要处理的本地图片，文章可直接使用")
        # 仍然 pbcopy 原文（如果用户期望）
        if not args.no_copy:
            try:
                subprocess.run(["pbcopy"], input=article_text, text=True, check=True)
                log("✓ 已复制原文到剪贴板")
            except Exception:
                pass
        sys.exit(0)

    bucket = os.environ.get("R2_BUCKET", "")
    account_id = os.environ.get("R2_ACCOUNT_ID", "")
    public_base = os.environ.get("R2_PUBLIC_URL_BASE", "").rstrip("/")

    client = None
    if not args.dry_run:
        client = boto3.client(
            "s3",
            endpoint_url=f"https://{account_id}.r2.cloudflarestorage.com",
            aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"],
            aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"],
            config=Config(signature_version="s3v4"),
        )

    new_article = article_text
    uploaded = 0
    cached = 0
    failed: list[str] = []

    for it in items:
        filename = it["filename"]
        alt = it["alt"]
        rel_path = it["rel_path"]

        # 定位本地文件
        local_path: Path | None = None
        if rel_path:
            candidate = (args.article.parent / rel_path).resolve()
            if candidate.exists():
                local_path = candidate
        if local_path is None:
            local_path = find_image_in_vault(filename, vault_root)

        if local_path is None or not local_path.exists():
            log(f"  ✗ 找不到本地文件：{filename}")
            failed.append(filename)
            continue

        h = file_hash(local_path)
        key = f"{args.slug}/{filename}"
        # URL 里的中文和空格需要 percent-encode，确保各渲染器兼容
        url_path = quote(key, safe="/")
        url = f"{public_base}/{url_path}"

        if cache.get(h) == url:
            log(f"  ⊙ 缓存命中：{filename}")
            cached += 1
        else:
            if args.dry_run:
                log(f"  → [dry-run] 将上传 {filename} → {key}")
            else:
                try:
                    upload_to_r2(client, bucket, key, local_path)
                    cache[h] = url
                    log(f"  ✓ 上传 {filename}")
                    uploaded += 1
                except Exception as e:
                    log(f"  ✗ 上传失败 {filename}: {e}")
                    failed.append(filename)
                    continue

        # 替换 markdown 引用（保留 alt 文字）
        new_ref = f"![{alt}]({url})"
        new_article = new_article.replace(it["match"], new_ref, 1)

    if not args.dry_run:
        save_cache(vault_root, cache)

    # 写发布版
    publish_path = args.article.with_name(args.article.stem + "-publish.md")
    publish_path.write_text(new_article, encoding="utf-8")
    log(f"发布版已保存：{publish_path}")

    # 复制到剪贴板
    if not args.no_copy and not args.dry_run:
        try:
            subprocess.run(["pbcopy"], input=new_article, text=True, check=True)
            log("✓ 已复制到剪贴板（Cmd+V 粘到 md2wechat.cn）")
        except Exception as e:
            log(f"⚠ pbcopy 失败：{e}")

    log("=" * 50)
    log(f"完成：上传 {uploaded}，缓存复用 {cached}，失败 {len(failed)}")
    if failed:
        log("失败列表（保留原本地引用）：")
        for f in failed:
            log(f"  - {f}")
        sys.exit(1)


if __name__ == "__main__":
    main()
