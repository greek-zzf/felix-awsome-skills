#!/usr/bin/env python3
"""
gen-images-codex.py

通过 Codex CLI 自动生成文章配图并插入到 markdown。

输入：
- prompt 清单（markdown，含 IMAGE-META 注释块）
- 目标文章（markdown）
- 输出图片目录（images/{slug}/）

工作流：
1. 解析 prompt 清单，按 seq 排序
2. 找到 is_cover 的封面图，独立调用 codex exec
3. 其余图用封面作为 -i reference 串行生成
4. 每张图：snapshot before → run → find new dir → mv & rename
5. 失败重试 1 次，仍失败标记 TODO
6. 修改文章：frontmatter 写 pic_dir，按 anchor 插入 ![[xx.png]]
7. 输出报告

用法：
  python3 gen-images-codex.py \
      --prompt-list /path/to/picture-prompt.md \
      --article /path/to/article.md \
      --output-dir /path/to/images/{slug} \
      --slug "{slug}"

设计要点（来自实测）：
- codex exec 的 -i 是变长参数，会贪婪吞 prompt → 必须用 stdin 传 prompt
- 图保存在 ~/.codex/generated_images/{session-uuid}/ig_*.png
- WebSocket tls handshake eof 报错可忽略，主链路走 HTTP
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import time
from pathlib import Path

CODEX_OUTPUT_DIR = Path.home() / ".codex" / "generated_images"
RETRY_COUNT = 1
TIMEOUT_SEC = 300  # 单张图最长 5 分钟


def log(msg: str) -> None:
    print(f"[gen-images] {msg}", flush=True)


# ─────────────────────────── parsing ───────────────────────────

META_BLOCK_RE = re.compile(r"<!--\s*IMAGE-META\s*\n(.*?)\n-->", re.DOTALL)
PROMPT_BLOCK_RE = re.compile(r"```(?:\w+)?\n(.*?)```", re.DOTALL)


def parse_meta(meta_text: str) -> dict:
    meta = {}
    for line in meta_text.strip().splitlines():
        line = line.strip()
        if not line or ":" not in line:
            continue
        key, _, val = line.partition(":")
        val = val.strip()
        # 简单类型转换
        if val.lower() == "true":
            val = True
        elif val.lower() == "false":
            val = False
        meta[key.strip()] = val
    return meta


def parse_prompt_list(path: Path) -> list[dict]:
    """从 prompt 清单文件提取所有图片定义。

    每张图必须有：
      <!-- IMAGE-META ... --> 块
      紧跟一个 ```...``` prompt 代码块
    """
    text = path.read_text(encoding="utf-8")
    images = []

    # 找所有 META 块的位置
    for meta_match in META_BLOCK_RE.finditer(text):
        meta = parse_meta(meta_match.group(1))

        # 从 META 块结束之后找最近的 prompt 代码块
        tail = text[meta_match.end():]
        prompt_match = PROMPT_BLOCK_RE.search(tail)
        if not prompt_match:
            log(f"⚠ 跳过：seq={meta.get('seq', '?')} 找不到 Prompt 代码块")
            continue

        prompt = prompt_match.group(1).strip()
        meta["prompt"] = prompt
        images.append(meta)

    # 按 seq 排序
    images.sort(key=lambda m: int(m.get("seq", 999)))
    return images


# ─────────────────────────── codex calling ───────────────────────────


def snapshot_codex_dirs() -> set[str]:
    if not CODEX_OUTPUT_DIR.exists():
        return set()
    return {p.name for p in CODEX_OUTPUT_DIR.iterdir() if p.is_dir()}


def run_codex(prompt: str, reference_image: Path | None = None) -> Path | None:
    """跑一次 codex exec，返回生成的图片路径，失败返回 None。"""
    before = snapshot_codex_dirs()

    cmd = ["codex", "exec", "--skip-git-repo-check"]
    if reference_image is not None:
        cmd.extend(["-i", str(reference_image)])

    log(f"  → 调用 codex {'(带 reference)' if reference_image else '(独立)'}")
    try:
        result = subprocess.run(
            cmd,
            input=prompt,
            text=True,
            capture_output=True,
            timeout=TIMEOUT_SEC,
        )
    except subprocess.TimeoutExpired:
        log(f"  ✗ codex 超时（>{TIMEOUT_SEC}s）")
        return None

    if result.returncode != 0:
        log(f"  ✗ codex 返回非零（{result.returncode}）")
        log(f"  stderr: {result.stderr[:300]}")
        return None

    # 找新出现的目录
    after = snapshot_codex_dirs()
    new_dirs = after - before
    if not new_dirs:
        log("  ✗ codex 退出但没有新生成目录")
        return None

    # 取第一个新目录里的 ig_*.png
    for new_dir in new_dirs:
        candidates = list((CODEX_OUTPUT_DIR / new_dir).glob("ig_*.png"))
        if candidates:
            return candidates[0]

    log("  ✗ 新目录里没有 ig_*.png")
    return None


def generate_image(
    image_meta: dict,
    output_path: Path,
    reference: Path | None,
) -> bool:
    """生成单张图（含重试），成功返回 True 并把文件移动到 output_path。"""
    for attempt in range(RETRY_COUNT + 1):
        if attempt > 0:
            log(f"  ↻ 重试 {attempt}/{RETRY_COUNT}")
            time.sleep(2)

        src = run_codex(image_meta["prompt"], reference)
        if src is None:
            continue

        output_path.parent.mkdir(parents=True, exist_ok=True)
        src.rename(output_path)
        log(f"  ✓ 入库 → {output_path.name} ({output_path.stat().st_size // 1024} KB)")
        return True

    return False


# ─────────────────────────── article patching ───────────────────────────


FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)


def update_or_add_frontmatter(article_text: str, slug: str, title: str | None = None) -> str:
    """确保文章有 frontmatter 且 pic_dir 正确。"""
    m = FRONTMATTER_RE.match(article_text)
    if m:
        fm = m.group(1)
        if re.search(r"^pic_dir:", fm, re.MULTILINE):
            fm = re.sub(r"^pic_dir:.*$", f"pic_dir: {slug}", fm, flags=re.MULTILINE)
        else:
            fm = fm.rstrip() + f"\npic_dir: {slug}"
        return f"---\n{fm}\n---\n" + article_text[m.end():]

    # 没有 frontmatter，加一个
    lines = [f"---"]
    if title:
        lines.append(f"title: {title}")
    lines.append(f"pic_dir: {slug}")
    lines.append("---")
    lines.append("")
    return "\n".join(lines) + "\n" + article_text


def insert_after_frontmatter(article_text: str, snippet: str) -> str:
    """在 frontmatter 之后插入任意 markdown snippet。"""
    m = FRONTMATTER_RE.match(article_text)
    if not m:
        # 无 frontmatter，插在文章最前
        return f"{snippet}\n\n" + article_text

    after = article_text[m.end():].lstrip("\n")
    return article_text[:m.end()] + f"\n{snippet}\n\n" + after


def insert_after_anchor(article_text: str, anchor: str, snippet: str) -> tuple[str, bool]:
    """在 anchor 字符串所在行之后插入 markdown snippet。

    返回 (新文本, 是否成功)。
    """
    idx = article_text.find(anchor)
    if idx == -1:
        return article_text, False

    # 找 anchor 所在行结尾
    line_end = article_text.find("\n", idx)
    if line_end == -1:
        line_end = len(article_text)

    insertion = f"\n\n{snippet}"
    new_text = article_text[:line_end] + insertion + article_text[line_end:]
    return new_text, True


# ─────────────────────────── main flow ───────────────────────────


def main():
    parser = argparse.ArgumentParser(description="自动生成文章配图并插入 markdown")
    parser.add_argument("--prompt-list", required=True, type=Path)
    parser.add_argument("--article", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--slug", required=True)
    parser.add_argument("--title", default=None, help="可选，没有 frontmatter 时用")
    parser.add_argument("--dry-run", action="store_true", help="只解析不生图")
    args = parser.parse_args()

    if not args.prompt_list.exists():
        log(f"✗ prompt 清单不存在：{args.prompt_list}")
        sys.exit(2)
    if not args.article.exists():
        log(f"✗ 文章不存在：{args.article}")
        sys.exit(2)

    images = parse_prompt_list(args.prompt_list)
    if not images:
        log("✗ prompt 清单里没找到任何 IMAGE-META 块")
        sys.exit(2)

    log(f"找到 {len(images)} 张图片定义")
    for img in images:
        log(f"  - seq={img.get('seq')} file={img.get('filename')} cover={img.get('is_cover', False)}")

    if args.dry_run:
        log("dry-run 完成，未实际生图")
        sys.exit(0)

    args.output_dir.mkdir(parents=True, exist_ok=True)

    # ── 阶段 1：生图 ─────────────────────────────────
    cover_path: Path | None = None
    success: list[dict] = []
    failed: list[dict] = []

    for img in images:
        seq = img.get("seq", "?")
        filename = img.get("filename")
        if not filename:
            log(f"⚠ seq={seq} 没有 filename 字段，跳过")
            failed.append(img)
            continue

        target = args.output_dir / filename

        # 已存在就跳过（断点续跑）
        if target.exists():
            log(f"图 {seq}（{filename}）已存在，跳过")
            if img.get("is_cover") and cover_path is None:
                cover_path = target
            success.append(img)
            continue

        log(f"生成图 {seq}: {filename}")

        if img.get("is_cover"):
            ok = generate_image(img, target, reference=None)
            if ok:
                cover_path = target
        else:
            if cover_path is None:
                log("  ⚠ 没有封面图作为 reference，独立生成")
            ok = generate_image(img, target, reference=cover_path)

        if ok:
            success.append(img)
        else:
            failed.append(img)

    # ── 阶段 2：改文章 ─────────────────────────────────

    log("修改文章")
    article_text = args.article.read_text(encoding="utf-8")
    article_text = update_or_add_frontmatter(article_text, args.slug, title=args.title)

    for img in images:
        filename = img.get("filename")
        if not filename:
            continue

        # 已经引用过就跳过
        if f"![[{filename}]]" in article_text:
            log(f"  ⊙ {filename} 已在文章里引用，跳过插入")
            continue

        in_failed = img in failed
        ref = f"![[{filename}]]"
        if in_failed:
            ref = f"<!-- TODO: 生成失败，需重试 {filename} -->"

        if img.get("is_cover") or img.get("position") == "top":
            article_text = insert_after_frontmatter(article_text, ref)
            log(f"  ✓ 封面插在 frontmatter 后：{filename}{' (TODO)' if in_failed else ''}")
            continue

        anchor = img.get("anchor")
        if not anchor:
            log(f"  ⚠ {filename} 没 anchor，append 到文末")
            article_text = article_text.rstrip() + f"\n\n{ref}\n"
            continue

        article_text, ok = insert_after_anchor(article_text, anchor, ref)
        if ok:
            log(f"  ✓ 按 anchor 插入 {filename}{' (TODO)' if in_failed else ''}")
        else:
            log(f"  ⚠ 找不到 anchor「{anchor[:30]}...」，append 到文末")
            article_text = article_text.rstrip() + f"\n\n{ref}\n"

    args.article.write_text(article_text, encoding="utf-8")

    # ── 阶段 3：报告 ─────────────────────────────────
    log("=" * 50)
    log(f"完成 {len(success)}/{len(images)} 张，失败 {len(failed)} 张")
    if failed:
        log("失败列表：")
        for img in failed:
            log(f"  - seq={img.get('seq')} {img.get('filename')}")
        sys.exit(1)

    sys.exit(0)


if __name__ == "__main__":
    main()
