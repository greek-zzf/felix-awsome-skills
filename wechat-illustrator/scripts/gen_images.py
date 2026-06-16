#!/usr/bin/env python3
"""
wechat-illustrator · gen_images.py  —— 配图清单 → 出图 → 插文 的总调度

读一份「配图清单」（带 IMAGE-META 块的 markdown），对每张图按 method 分派生产方式：

  method: ai          → Codex 生成暖色手绘插画（无文字铁律；用封面当 reference 统一画风）
  method: html-card   → render_cards.py 渲染清晰中文卡片（对比/清单/金句/流程/数据）
  method: screenshot  → 不自动生成，只在文章里预埋占位 + 截图指引（用户手动补图）

出完图后，统一改一次文章：frontmatter 写 pic_dir，按 anchor / 封面位置插入 ![[xx.png]]。
—— 这是「模式①：自动插图」的引擎。「模式②：只给清单」不跑本脚本，助手直接写清单文件即可；
   想先校验清单格式，用 --dry-run。

IMAGE-META 字段：
  seq        必填，排序用（整数）
  filename   必填，输出文件名（如 03-compare.png）
  method     ai | html-card | screenshot（缺省 = ai）
  is_cover   true 时插在 frontmatter 后；封面优先生成并作为 AI 图的 reference
  position   top 时也插在 frontmatter 后
  anchor     正文里的一段原文，图插在该行之后
  card_type  method=html-card 必填：compare|checklist|quote|flow|stat
  ratio      可选，传给卡片渲染（16:9 / 2.35:1 / 1:1 / 4:3）
  note       method=screenshot 的截图指引

META 块之后紧跟一个代码块（在下一个 IMAGE-META 之前）：
  method=ai         → ```  ...prompt...  ```      （纯文本 prompt）
  method=html-card  → ```card  {...JSON 卡片规格...}  ```   （render_cards 的 spec）
  method=screenshot → 不需要代码块

用法：
  # 先干跑，校验清单格式（不出图、不改文章）
  python3 gen_images.py --list 配图清单.md --article 文章.md --output-dir images/{slug} --slug {slug} --dry-run

  # 实际出图 + 插文
  python3 gen_images.py --list 配图清单.md --article 文章.md --output-dir images/{slug} --slug {slug}
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

# 同目录的卡片渲染引擎
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_cards  # noqa: E402

CODEX_OUTPUT_DIR = Path.home() / ".codex" / "generated_images"
RETRY_COUNT = 1
TIMEOUT_SEC = 300  # 单张 AI 图最长 5 分钟

# 家族风 preset —— 每条 AI prompt 前置它，锁死暖色手绘画风（无文字）。
# 与 assets/card-templates/theme.css 同一套品牌色，让 AI 插画 / HTML 卡 / 文章 HTML 三者同家族。
STYLE_PRESET = (
    "Warm hand-drawn editorial illustration, soft gouache & colored-pencil texture, "
    "cozy muted palette (terracotta #C76E3A, cream #F5EFE0, soft teal/sage #87A878, "
    "warm orange #E8985A, deep brown ink #4A3728), gentle warm lighting, friendly tone, "
    "clean composition, no text."
)


def log(msg: str) -> None:
    print(f"[gen-images] {msg}", flush=True)


# ─────────────────────────── 解析配图清单 ───────────────────────────

META_BLOCK_RE = re.compile(r"<!--\s*IMAGE-META\s*\n(.*?)\n-->", re.DOTALL)
FENCED_RE = re.compile(r"```(\w+)?\n(.*?)```", re.DOTALL)


def parse_meta(meta_text: str) -> dict:
    meta: dict = {}
    for line in meta_text.strip().splitlines():
        line = line.strip()
        if not line or ":" not in line:
            continue
        key, _, val = line.partition(":")
        val = val.strip()
        if val.lower() == "true":
            val = True
        elif val.lower() == "false":
            val = False
        meta[key.strip()] = val
    return meta


def parse_checklist(path: Path) -> list[dict]:
    """提取所有图片定义。每张图 = 一个 IMAGE-META 块 +（可选）紧随的代码块。

    用「当前 META 到下一个 META 之间」的区间来圈定每张图自己的代码块，
    这样 method=screenshot（无代码块）不会误吞下一张图的块。
    """
    text = path.read_text(encoding="utf-8")
    matches = list(META_BLOCK_RE.finditer(text))
    images: list[dict] = []

    for i, m in enumerate(matches):
        meta = parse_meta(m.group(1))
        method = str(meta.get("method") or "ai").strip().lower()
        meta["method"] = method

        span_end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        span = text[m.end():span_end]
        block = FENCED_RE.search(span)
        meta["_lang"] = (block.group(1) or "").strip().lower() if block else ""
        meta["_block"] = block.group(2).strip() if block else ""

        images.append(meta)

    images.sort(key=lambda d: int(d.get("seq", 999)))
    return images


def validate(img: dict) -> str | None:
    """返回一条错误说明，或 None 表示 OK。"""
    if not img.get("filename"):
        return "缺 filename"
    method = img["method"]
    if method == "ai":
        if not img.get("_block"):
            return "method=ai 但找不到 prompt 代码块"
    elif method == "html-card":
        if not img.get("card_type"):
            return "method=html-card 但缺 card_type"
        if img["card_type"] not in render_cards.EMITTERS:
            return f"未知 card_type：{img['card_type']}（可用：{', '.join(render_cards.EMITTERS)}）"
        if not img.get("_block"):
            return "method=html-card 但找不到 ```card 规格代码块"
        try:
            json.loads(img["_block"])
        except json.JSONDecodeError as e:
            return f"card 规格不是合法 JSON：{e}"
    elif method == "screenshot":
        pass  # 不生成，无需代码块
    else:
        return f"未知 method：{method}（可用：ai / html-card / screenshot）"
    return None


# ─────────────────────────── 生产：AI（Codex）───────────────────────────


def snapshot_codex_dirs() -> set[str]:
    if not CODEX_OUTPUT_DIR.exists():
        return set()
    return {p.name for p in CODEX_OUTPUT_DIR.iterdir() if p.is_dir()}


def with_preset(prompt: str) -> str:
    """前置家族风 preset；若 prompt 已含画风签名则不重复。"""
    low = prompt.lower()
    if "gouache" in low or "hand-drawn editorial" in low:
        return prompt
    return f"{STYLE_PRESET}\n\n{prompt}"


def run_codex(prompt: str, reference: Path | None) -> Path | None:
    before = snapshot_codex_dirs()
    cmd = ["codex", "exec", "--skip-git-repo-check"]
    if reference is not None:
        cmd.extend(["-i", str(reference)])

    log(f"  → 调用 codex {'(带 reference)' if reference else '(独立)'}")
    try:
        # -i 是变长参数会贪婪吞 prompt → prompt 必须走 stdin
        result = subprocess.run(
            cmd, input=with_preset(prompt), text=True,
            capture_output=True, timeout=TIMEOUT_SEC,
        )
    except subprocess.TimeoutExpired:
        log(f"  ✗ codex 超时（>{TIMEOUT_SEC}s）")
        return None

    if result.returncode != 0:
        log(f"  ✗ codex 返回非零（{result.returncode}）: {result.stderr[:200]}")
        return None

    new_dirs = snapshot_codex_dirs() - before
    for d in new_dirs:
        candidates = sorted((CODEX_OUTPUT_DIR / d).glob("ig_*.png"))
        if candidates:
            return candidates[0]
    log("  ✗ codex 退出但没找到新生成的 ig_*.png")
    return None


def generate_ai(img: dict, target: Path, reference: Path | None) -> bool:
    for attempt in range(RETRY_COUNT + 1):
        if attempt > 0:
            log(f"  ↻ 重试 {attempt}/{RETRY_COUNT}")
            time.sleep(2)
        src = run_codex(img["_block"], reference)
        if src is None:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(target))  # 跨卷安全
        log(f"  ✓ 入库 → {target.name} ({target.stat().st_size // 1024} KB)")
        return True
    return False


# ─────────────────────────── 生产：HTML 卡片 ───────────────────────────


def generate_card(img: dict, target: Path) -> bool:
    spec = json.loads(img["_block"])
    if img.get("ratio") and "ratio" not in spec:
        spec["ratio"] = img["ratio"]
    try:
        render_cards.render_card(img["card_type"], spec, target)
        return True
    except Exception as e:  # noqa: BLE001 — 渲染失败要兜住，继续别的图
        log(f"  ✗ 卡片渲染失败：{e}")
        return False


# ─────────────────────────── 改文章 ───────────────────────────

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)


def update_or_add_frontmatter(text: str, slug: str, title: str | None) -> str:
    m = FRONTMATTER_RE.match(text)
    if m:
        fm = m.group(1)
        if re.search(r"^pic_dir:", fm, re.MULTILINE):
            fm = re.sub(r"^pic_dir:.*$", f"pic_dir: {slug}", fm, flags=re.MULTILINE)
        else:
            fm = fm.rstrip() + f"\npic_dir: {slug}"
        return f"---\n{fm}\n---\n" + text[m.end():]
    lines = ["---"]
    if title:
        lines.append(f"title: {title}")
    lines.append(f"pic_dir: {slug}")
    lines.append("---\n")
    return "\n".join(lines) + "\n" + text


def insert_after_frontmatter(text: str, snippet: str) -> str:
    m = FRONTMATTER_RE.match(text)
    if not m:
        return f"{snippet}\n\n" + text
    after = text[m.end():].lstrip("\n")
    return text[:m.end()] + f"\n{snippet}\n\n" + after


def insert_after_anchor(text: str, anchor: str, snippet: str) -> tuple[str, bool]:
    idx = text.find(anchor)
    if idx == -1:
        return text, False
    line_end = text.find("\n", idx)
    if line_end == -1:
        line_end = len(text)
    return text[:line_end] + f"\n\n{snippet}" + text[line_end:], True


# ─────────────────────────── 主流程 ───────────────────────────


def main():
    p = argparse.ArgumentParser(description="配图清单 → 出图 → 插文")
    p.add_argument("--list", required=True, type=Path, help="配图清单 markdown（含 IMAGE-META）")
    p.add_argument("--article", required=True, type=Path)
    p.add_argument("--output-dir", required=True, type=Path, help="images/{slug}")
    p.add_argument("--slug", required=True)
    p.add_argument("--title", default=None, help="文章无 frontmatter 时用")
    p.add_argument("--dry-run", action="store_true", help="只解析校验，不出图不改文章")
    args = p.parse_args()

    if not args.list.exists():
        log(f"✗ 配图清单不存在：{args.list}"); sys.exit(2)
    if not args.article.exists():
        log(f"✗ 文章不存在：{args.article}"); sys.exit(2)

    images = parse_checklist(args.list)
    if not images:
        log("✗ 清单里没找到任何 IMAGE-META 块"); sys.exit(2)

    log(f"找到 {len(images)} 张图：")
    bad = False
    for img in images:
        err = validate(img)
        flag = f"  ✗ {err}" if err else ""
        extra = f" card={img.get('card_type')}" if img["method"] == "html-card" else ""
        log(f"  - seq={img.get('seq')} [{img['method']}]{extra} {img.get('filename')}"
            f"{' (封面)' if img.get('is_cover') else ''}{flag}")
        bad = bad or bool(err)

    if bad:
        log("✗ 清单有错（见上），先修清单再跑"); sys.exit(2)
    if args.dry_run:
        log("dry-run 完成：清单格式 OK，未出图"); sys.exit(0)

    args.output_dir.mkdir(parents=True, exist_ok=True)

    # ── 阶段 1：生产 ───────────────────────────
    # 先出封面（若是 AI 图，作为后续 AI 图的 reference 统一画风），再出其余。
    cover = next((i for i in images if i.get("is_cover")), None)
    gen_order = ([cover] if cover else []) + [i for i in images if i is not cover]

    cover_path: Path | None = None
    success, failed, manual = [], [], []

    for img in gen_order:
        seq, filename, method = img.get("seq", "?"), img["filename"], img["method"]
        target = args.output_dir / filename

        if method == "screenshot":
            log(f"图 {seq}（{filename}）：截图项，跳过生成，文章里预埋占位")
            manual.append(img)
            continue

        if target.exists():  # 断点续跑
            log(f"图 {seq}（{filename}）已存在，跳过生成")
            if img.get("is_cover"):
                cover_path = target
            success.append(img)
            continue

        log(f"生成图 {seq}（{filename}）[{method}]")
        if method == "ai":
            ref = None if img.get("is_cover") else cover_path
            if ref is None and not img.get("is_cover"):
                log("  ⚠ 暂无封面 reference，独立生成")
            ok = generate_ai(img, target, ref)
            if ok and img.get("is_cover"):
                cover_path = target
        else:  # html-card
            ok = generate_card(img, target)

        (success if ok else failed).append(img)

    # ── 阶段 2：改文章 ───────────────────────────
    log("改文章")
    text = args.article.read_text(encoding="utf-8")
    text = update_or_add_frontmatter(text, args.slug, args.title)

    for img in images:  # 按 seq 顺序插
        filename = img["filename"]
        if f"![[{filename}]]" in text:
            log(f"  ⊙ {filename} 已引用，跳过")
            continue

        if img in failed:
            ref = f"<!-- TODO: 生成失败，需重试 {filename} -->"
        elif img in manual:
            note = img.get("note", "手动截图后放入图片目录")
            ref = f"<!-- 📷 截图：{note} -->\n![[{filename}]]"
        else:
            ref = f"![[{filename}]]"

        if img.get("is_cover") or img.get("position") == "top":
            text = insert_after_frontmatter(text, ref)
            log(f"  ✓ 封面/顶部 → {filename}")
            continue

        anchor = img.get("anchor")
        if not anchor:
            log(f"  ⚠ {filename} 无 anchor，append 文末")
            text = text.rstrip() + f"\n\n{ref}\n"
            continue

        text, ok = insert_after_anchor(text, anchor, ref)
        log(f"  {'✓ 按 anchor 插入' if ok else '⚠ anchor 没找到，append 文末'} {filename}")
        if not ok:
            text = text.rstrip() + f"\n\n{ref}\n"

    args.article.write_text(text, encoding="utf-8")

    # ── 阶段 3：报告 ───────────────────────────
    log("=" * 48)
    log(f"完成：成功 {len(success)} · 截图待补 {len(manual)} · 失败 {len(failed)}（共 {len(images)}）")
    if manual:
        log("截图待补（手动放入 %s）：" % args.output_dir)
        for img in manual:
            log(f"  - {img['filename']}：{img.get('note', '')}")
    if failed:
        log("失败（需重试）：")
        for img in failed:
            log(f"  - seq={img.get('seq')} {img['filename']}")
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
