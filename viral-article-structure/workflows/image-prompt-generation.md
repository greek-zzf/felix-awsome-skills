# 配图生成指南（已迁移到 `wechat-illustrator` skill）

> **使用时机**：Phase C（可选）——用户在文章定稿后说「给这篇配图」。

配图能力已抽成独立 skill **`wechat-illustrator`**，本文件只留指针，避免规则两份漂移。

## 怎么用

直接调用 `wechat-illustrator` skill。它做三件这份旧文档做不到的事：

1. **按「数据墨水比」决定该不该配、配什么**——不再按字数节奏堆装饰图。
2. **按内容选生产方式**：无文字的场景/类比/封面 → AI 暖色手绘插画；需要清晰中文的对比/清单/流程/金句/数据 → **HTML→PNG 卡片**（根治 AI 画中文的鬼画符）；真实 UI/后台 → 截图。
3. **两种输出**：① 直接把图插进文章，或 ② 产出一份配图清单（用户自己决定何时出图）。

封面 2.35:1 必配。规则、IMAGE-META 规范、AI prompt cookbook、HTML 卡片字段、QA 自检，全在
`~/.claude/skills/wechat-illustrator/`（`SKILL.md` + `references/`）。

## 兼容说明

- 旧的 `scripts/gen-images-codex.py` 仍在原地（向后兼容），但 AI 生图逻辑已并入新 skill 的
  `scripts/gen_images.py`，并新增了 HTML 卡片与截图两种生产方式。新工作一律走新 skill。
- 发布 / R2 上传仍由 `scripts/publish-prepare.py` + `workflows/publish-to-wechat.md` 负责，**不受影响**。
