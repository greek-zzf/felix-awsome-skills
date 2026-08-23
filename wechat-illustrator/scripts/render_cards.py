#!/usr/bin/env python3
"""
wechat-illustrator · render_cards.py

把「卡片规格（card spec）」渲染成 PNG —— 用本机 Chrome 无头截图，零 npm 依赖。
解决 AI 扩散模型画不出清晰中文的问题：对比 / 清单 / 金句 / 流程 / 数据 这类
需要清晰中文的图，走 HTML→PNG，而不是丢给 AI 画成鬼画符。

样式唯一真相：assets/card-templates/theme.css（Guizang Editorial / Swiss 双视觉系统）。
结构在本文件的 emit_* 函数里。两者配合 = 一张卡。

可独立用，也被 gen_images.py import。

用法（独立）：
  # 用 JSON 文件出一张对比卡
  python3 render_cards.py --type compare --spec card.json --out /tmp/x.png

  # 内联 JSON
  python3 render_cards.py --type quote --spec-json '{"text":"先想清楚再写代码","src":"—— Felix"}' --out /tmp/q.png

  # 出一套示例（5 种卡各一张），用来快速看风格
  python3 render_cards.py --demo --out-dir /tmp/wxi-demo

卡片类型与字段见 references/html-card-guide.md。
"""

from __future__ import annotations

import argparse
import html
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
THEME_CSS_PATH = SKILL_DIR / "assets" / "card-templates" / "theme.css"

# 画布尺寸（逻辑像素；渲染时 ×2 出 retina）
RATIOS = {
    "16:9":   (1920, 1080),   # 正文卡默认
    "2.35:1": (2350, 1000),   # 横版封面（与 AI 封面同比例）
    "1:1":    (1080, 1080),   # 方图
    "4:3":    (1600, 1200),   # 偶尔用
}
DEFAULT_RATIO = "16:9"
SCALE = 2  # device scale factor，出图 retina
DEFAULT_STYLE_MODE = "editorial"
STYLE_MODES = {"editorial", "swiss"}
EDITORIAL_THEMES = {
    "ink-classic", "indigo-porcelain", "forest-ink", "kraft-paper", "dune", "midnight-ink",
}
SWISS_THEMES = {"ikb", "lemon-yellow", "lemon-green", "safety-orange"}


def log(msg: str) -> None:
    print(f"[render-cards] {msg}", flush=True)


def e(s) -> str:
    """HTML 转义（卡片内容是纯文本短句，全部转义最安全）。"""
    return html.escape(str(s), quote=True)


def resolve_style(spec: dict) -> tuple[str, str]:
    """校验并返回 (style_mode, theme)。"""
    style_mode = str(spec.get("style_mode", DEFAULT_STYLE_MODE)).strip().lower()
    if style_mode not in STYLE_MODES:
        raise ValueError(f"未知 style_mode：{style_mode}（可用：{', '.join(sorted(STYLE_MODES))}）")
    default_theme = "ink-classic" if style_mode == "editorial" else "ikb"
    theme = str(spec.get("theme", default_theme)).strip().lower()
    allowed_themes = EDITORIAL_THEMES if style_mode == "editorial" else SWISS_THEMES
    if theme not in allowed_themes:
        raise ValueError(
            f"{style_mode} 不支持 theme={theme}（可用：{', '.join(sorted(allowed_themes))}）"
        )
    return style_mode, theme


# ─────────────────────────── 各卡片结构 emitter ───────────────────────────
# 每个 emitter 接收 spec dict，返回 <div class="card">...</div> 内层 HTML。

def _header(spec: dict) -> str:
    """通用：kicker + title + rule。title 缺省则整块不出。"""
    parts = []
    if spec.get("kicker"):
        parts.append(f'<div class="kicker">{e(spec["kicker"])}</div>')
    if spec.get("title"):
        parts.append(f'<h1 class="title">{e(spec["title"])}</h1>')
        parts.append('<div class="rule"></div>')
    return "\n".join(parts)


def _foot(spec: dict) -> str:
    return f'<div class="foot">{e(spec["foot"])}</div>' if spec.get("foot") else ""


def emit_compare(spec: dict) -> str:
    """对比卡：左右映射 / A vs B / 类比对照。
    spec: title, kicker?, head:[左,右], connector?(默认=), rows:[{left,left_label?,right,right_label?,accent?}], foot?
    """
    head = spec.get("head", ["", ""])
    conn = e(spec.get("connector", "="))
    rows_html = []
    for r in spec.get("rows", []):
        acc = " mapcell--accent" if r.get("accent") else ""
        ll = f'<div class="lbl">{e(r["left_label"])}</div>' if r.get("left_label") else ""
        rl = f'<div class="lbl">{e(r["right_label"])}</div>' if r.get("right_label") else ""
        rows_html.append(f'''      <div class="maprow">
        <div class="mapcell{acc}">{ll}<div class="main">{e(r.get("left",""))}</div></div>
        <div class="mapeq">{conn}</div>
        <div class="mapcell{acc}">{rl}<div class="main">{e(r.get("right",""))}</div></div>
      </div>''')
    head_html = ""
    if any(head):
        head_html = f'''      <div class="maphead">
        <div class="h-left">{e(head[0])}</div>
        <div class="h-gap"></div>
        <div class="h-right">{e(head[1] if len(head) > 1 else "")}</div>
      </div>'''
    return f'''{_header(spec)}
  <div class="body">
    <div class="maplist">
{head_html}
{chr(10).join(rows_html)}
    </div>
  </div>
  {_foot(spec)}'''


def emit_checklist(spec: dict) -> str:
    """清单卡：编号要点。
    spec: title, kicker?, items:[{main, desc?}], foot?  （自动编号 1..n）
    """
    rows = []
    for i, it in enumerate(spec.get("items", []), 1):
        desc = f'<div class="desc">{e(it["desc"])}</div>' if it.get("desc") else ""
        rows.append(f'''      <div class="checkrow">
        <div class="checknum">{i}</div>
        <div class="text"><div class="main">{e(it.get("main",""))}</div>{desc}</div>
      </div>''')
    return f'''{_header(spec)}
  <div class="body">
    <div class="checklist">
{chr(10).join(rows)}
    </div>
  </div>
  {_foot(spec)}'''


def emit_quote(spec: dict) -> str:
    """金句卡：大引文。
    spec: text, src?, kicker?
    """
    src = f'<div class="src">{e(spec["src"])}</div>' if spec.get("src") else ""
    kicker = f'<div class="kicker">{e(spec["kicker"])}</div>' if spec.get("kicker") else ""
    return f'''{kicker}
  <div class="quote">
    <div class="mark">“</div>
    <div class="text">{e(spec.get("text",""))}</div>
    {src}
  </div>'''


def emit_flow(spec: dict) -> str:
    """流程卡：竖向步骤。
    spec: title, kicker?, steps:[{main, desc?}], foot?
    """
    steps = spec.get("steps", [])
    rows = []
    for idx, st in enumerate(steps):
        desc = f'<div class="desc">{e(st["desc"])}</div>' if st.get("desc") else ""
        line = '<div class="line"></div>' if idx < len(steps) - 1 else ""
        rows.append(f'''      <div class="flowstep">
        <div style="display:flex;flex-direction:column;align-items:center;align-self:stretch">
          <div class="dot"></div>{line}
        </div>
        <div class="text"><div class="main">{e(st.get("main",""))}</div>{desc}</div>
      </div>''')
    return f'''{_header(spec)}
  <div class="body">
    <div class="flow">
{chr(10).join(rows)}
    </div>
  </div>
  {_foot(spec)}'''


def emit_stat(spec: dict) -> str:
    """数据卡：1-4 个大数字。
    spec: title?, kicker?, stats:[{num, unit?, lbl, sub?}], foot?
    """
    cells = []
    for s in spec.get("stats", []):
        unit = f'<span class="unit">{e(s["unit"])}</span>' if s.get("unit") else ""
        sub = f'<div class="sub">{e(s["sub"])}</div>' if s.get("sub") else ""
        cells.append(f'''      <div class="stat">
        <div class="num">{e(s.get("num",""))}{unit}</div>
        <div class="lbl">{e(s.get("lbl",""))}</div>{sub}
      </div>''')
    return f'''{_header(spec)}
  <div class="body">
    <div class="stats">
{chr(10).join(cells)}
    </div>
  </div>
  {_foot(spec)}'''


EMITTERS = {
    "compare": emit_compare,
    "checklist": emit_checklist,
    "quote": emit_quote,
    "flow": emit_flow,
    "stat": emit_stat,
}


# ─────────────────────────── 组装 + 渲染 ───────────────────────────

def build_html(card_type: str, spec: dict) -> tuple[str, int, int]:
    """返回 (完整 HTML, 宽, 高)。theme.css 内联，自包含，可从任意目录渲染。"""
    if card_type not in EMITTERS:
        raise ValueError(f"未知卡片类型：{card_type}（可用：{', '.join(EMITTERS)}）")
    ratio = spec.get("ratio", DEFAULT_RATIO)
    if ratio not in RATIOS:
        raise ValueError(f"未知比例：{ratio}（可用：{', '.join(RATIOS)}）")
    w, h = RATIOS[ratio]
    style_mode, theme = resolve_style(spec)
    inner = EMITTERS[card_type](spec)
    css = THEME_CSS_PATH.read_text(encoding="utf-8")
    attrs = f'data-style="{e(style_mode)}" data-theme="{e(theme)}"'
    full = f'''<!DOCTYPE html>
<html lang="zh-CN" {attrs}><head><meta charset="UTF-8"><style>
{css}
</style></head><body>
<div class="card" style="--w:{w}px;--h:{h}px">
  {inner}
</div>
</body></html>'''
    return full, w, h


def find_chrome() -> str:
    """找到 Chrome/Chromium/Edge 可执行文件。"""
    if os.environ.get("CHROME_BIN"):
        return os.environ["CHROME_BIN"]
    candidates = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        shutil.which("google-chrome-stable"),
        shutil.which("chromium"),
        shutil.which("chrome"),
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    raise FileNotFoundError(
        "找不到 Chrome。请装 Google Chrome，或设环境变量 CHROME_BIN 指向浏览器可执行文件。"
    )


def render_html(full_html: str, out_path: Path, w: int, h: int) -> None:
    """HTML 字符串 → PNG（Chrome 无头截图，×2 retina）。"""
    chrome = find_chrome()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_html = out_path.with_suffix(".html")
    tmp_html.write_text(full_html, encoding="utf-8")
    try:
        cmd = [
            chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
            f"--force-device-scale-factor={SCALE}",
            f"--window-size={w},{h}",
            f"--screenshot={out_path}",
            f"file://{tmp_html}",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if not out_path.exists():
            # 回退：老 Chrome 用 --headless
            cmd[1] = "--headless"
            subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if not out_path.exists():
            raise RuntimeError(f"Chrome 截图失败：{res.stderr[:300]}")
    finally:
        tmp_html.unlink(missing_ok=True)


def render_card(card_type: str, spec: dict, out_path: Path) -> Path:
    """卡片规格 → PNG，返回输出路径。"""
    full, w, h = build_html(card_type, spec)
    render_html(full, out_path, w, h)
    log(f"✓ {card_type} → {out_path.name} ({w}×{h} @{SCALE}x)")
    return out_path


# ─────────────────────────── 示例（--demo）───────────────────────────

DEMO = {
    "compare": {
        "kicker": "类比 · ANALOGY", "title": "四种生意 = 四种产品模式",
        "head": ["餐饮", "软件产品"],
        "rows": [
            {"left_label": "高频复购", "left": "奶茶店", "right_label": "每天都打开", "right": "订阅制 App"},
            {"left_label": "一次性消费", "left": "路边快餐", "right_label": "用完即走", "right": "买断小工具"},
            {"left_label": "重决策投入", "left": "正餐大菜", "right_label": "深度使用", "right": "项目制重型应用"},
            {"left_label": "走量规模", "left": "团餐宴席", "right_label": "按规模收费", "right": "企业 API / 工作流", "accent": True},
        ],
        "foot": "wechat-illustrator · 示例",
    },
    "checklist": {
        "kicker": "省钱清单", "title": "独立开发者的 4 个工具选择原则",
        "items": [
            {"main": "免费够用就别付费", "desc": "省下的每一块都是利润"},
            {"main": "一个工具解决多个问题", "desc": "减少订阅、减少心智负担"},
            {"main": "本地优先，少依赖云", "desc": "可控、可重复、不被锁定"},
            {"main": "能跑通比好看重要", "desc": "先上线，再迭代"},
        ],
        "foot": "wechat-illustrator · 示例",
    },
    "quote": {
        "kicker": "金句", "text": "不要让 AI 先写代码，先让它帮你缩小范围。", "src": "—— 全职出海半年",
    },
    "flow": {
        "kicker": "流程 · FLOW", "title": "从想法到上线",
        "steps": [
            {"main": "市场调研", "desc": "看竞品、看吐槽、看有多少人愿意付钱"},
            {"main": "做最小可用版本", "desc": "一周内能跑通核心功能"},
            {"main": "上线收钱", "desc": "先验证有人买，再谈打磨"},
            {"main": "按反馈迭代", "desc": "用户说的，比你想的重要"},
        ],
        "foot": "wechat-illustrator · 示例",
    },
    "stat": {
        "kicker": "半年成绩单", "title": "全职出海半年",
        "stats": [
            {"num": "1000", "unit": "元", "lbl": "总收入", "sub": "是的，就一千块"},
            {"num": "6", "unit": "个", "lbl": "上线产品", "sub": "大多没人用"},
            {"num": "1", "unit": "人", "lbl": "全公司", "sub": "我自己"},
        ],
        "foot": "wechat-illustrator · 示例",
    },
}


def run_demo(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for t, spec in DEMO.items():
        render_card(t, spec, out_dir / f"demo-{t}.png")
    log(f"示例已出：{out_dir}")


# ─────────────────────────── CLI ───────────────────────────

def main():
    p = argparse.ArgumentParser(description="卡片规格 → PNG（Chrome 无头）")
    p.add_argument("--type", choices=list(EMITTERS), help="卡片类型")
    p.add_argument("--spec", type=Path, help="卡片规格 JSON 文件")
    p.add_argument("--spec-json", help="内联 JSON 字符串")
    p.add_argument("--out", type=Path, help="输出 PNG 路径")
    p.add_argument("--demo", action="store_true", help="出一套 5 种卡示例")
    p.add_argument("--out-dir", type=Path, default=Path("/tmp/wxi-demo"), help="--demo 输出目录")
    args = p.parse_args()

    if args.demo:
        run_demo(args.out_dir)
        return

    if not (args.type and args.out):
        p.error("需要 --type 和 --out（或用 --demo）")
    if args.spec_json:
        spec = json.loads(args.spec_json)
    elif args.spec:
        spec = json.loads(args.spec.read_text(encoding="utf-8"))
    else:
        p.error("需要 --spec 或 --spec-json")
    render_card(args.type, spec, args.out)


if __name__ == "__main__":
    main()
