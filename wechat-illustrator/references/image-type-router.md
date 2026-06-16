# 图片类型路由器 + IMAGE-META 规范

每个通过「决策三问」的配图点，按「它要传达什么」选生产方式。这是 skill 的引擎。

## 路由表

| 内容性质 | 生产方式 | method | 文字 | 比例默认 |
|---|---|---|---|---|
| 场景 / 概念 / 类比意象 / 情绪 / 氛围 / 叙事封面 | AI 暖色手绘插画 | `ai` | **无文字铁律** | 封面 2.35:1 |
| 对比 / 清单 / 流程 / 金句 / 数据 | HTML→PNG 卡片 | `html-card` | 清晰中文 | 16:9 |
| 真实产品 / UI / 后台 / 聊天记录 证据 | 截图加框 | `screenshot` | 保留原文字 | 原图 |
| 删了文章不会变难懂 | 不配图 | — | — | — |

## 各生产方式细则

### method: ai —— AI 暖色手绘插画
- **只用于无文字的内容**：封面氛围、抽象概念、类比意象、情绪场景、叙事画面。
- **铁律：图里不出现任何文字**（包括标题、标签、UI 字、水印）。要传达的字进正文或图注。
- 画风锁死「暖色手绘编辑风」家族 preset，写法见 `ai-prompt-cookbook.md`。
- 封面优先生成，并作为后续 AI 图的 `-i` reference，保证整篇画风统一。
- 工具：`scripts/gen_images.py`（内部调 Codex CLI）。

### method: html-card —— 清晰中文卡片
- **凡是需要清晰中文/数字/结构的图，一律走这里**，绝不丢给 AI。
- 5 种卡：`compare`（对比/类比映射）、`checklist`（编号要点）、`quote`（金句）、`flow`（竖向流程）、`stat`（大数字）。
- 暖色品牌主题，与 AI 插画、文章 HTML 同家族。字段、品牌色、渲染命令见 `html-card-guide.md`。
- 工具：`scripts/render_cards.py`（本机 Chrome 无头截图，零 npm 依赖）。

### method: screenshot —— 截图加框
- 用于**真实证据**：产品 UI、后台数据、App Store 审核页、聊天记录、邮件。
- skill 不自动生成，只在清单/文章里**预埋占位 + 截图指引**（`note` 字段写清楚截什么、怎么加框）。
- 用户手动截图后放进 `images/{slug}/{filename}`，文章里的 `![[filename]]` 自动生效。
- 加框风格建议：白色/奶油底 + 圆角 + 轻微投影，与暖色家族一致。

## IMAGE-META 规范

每张图 = 一个 `<!-- IMAGE-META ... -->` 注释块 +（ai / html-card 时）紧随的一个代码块。
`gen_images.py` 按「当前 META 到下一个 META 之间」圈定每张图的代码块。

### 通用字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `seq` | ✅ | 整数，排序用 |
| `filename` | ✅ | 输出文件名，建议 `01-cover.png` `02-compare.png` 这样带序号 |
| `method` | — | `ai`（缺省）/ `html-card` / `screenshot` |
| `is_cover` | — | `true` 时插在 frontmatter 后；AI 封面会被当作后续图的 reference |
| `position` | — | `top` 时也插在 frontmatter 后 |
| `anchor` | — | 正文里的一段**原文**（图插在该行之后）；封面/top 不需要 |
| `card_type` | html-card 必填 | `compare`/`checklist`/`quote`/`flow`/`stat` |
| `ratio` | — | `16:9`(默认) / `2.35:1`(封面) / `1:1` / `4:3` |
| `note` | screenshot 用 | 截图指引：截什么、怎么加框 |

> `anchor` 要抄**文章里真实存在的一句话**（足够独特、能唯一定位），脚本用字符串匹配定位。抄错或太短会匹配失败，图会被 append 到文末。

### 示例：AI 封面（method: ai）

```text
<!-- IMAGE-META
seq: 1
filename: 01-cover.png
method: ai
is_cover: true
position: top
ratio: 2.35:1
-->
```（紧跟一个纯文本 prompt 代码块）
A cozy top-down desk scene: a laptop showing a simple app beside a steaming cup,
warm afternoon light, a few sketchbooks. Mood: a calm, hopeful indie maker.
```（prompt 里不要出现任何要显示的文字）
```

### 示例：对比卡（method: html-card）

````text
<!-- IMAGE-META
seq: 2
filename: 02-compare.png
method: html-card
card_type: compare
anchor: 其实四种生意对应四种产品模式
-->
```card
{
  "kicker": "类比 · ANALOGY",
  "title": "四种生意 = 四种产品模式",
  "head": ["餐饮", "软件产品"],
  "rows": [
    {"left_label": "高频复购", "left": "奶茶店", "right_label": "每天都打开", "right": "订阅制 App"},
    {"left_label": "走量规模", "left": "团餐宴席", "right_label": "按规模收费", "right": "企业 API", "accent": true}
  ]
}
```
````

> html-card 的代码块用 ```` ```card ```` 标记，内容是 `render_cards.py` 的 spec（JSON）。各卡 spec 字段见 `html-card-guide.md`。

### 示例：截图占位（method: screenshot，无代码块）

```text
<!-- IMAGE-META
seq: 3
filename: 03-review.png
method: screenshot
anchor: 然后我提交了 App Store 审核
note: 截 App Store Connect「等待审核」状态页，加白色圆角边框
-->
```

## 插入逻辑（gen_images.py 阶段 2）

- `is_cover` 或 `position: top` → 插在 frontmatter 之后（文章顶部）。
- 有 `anchor` → 插在 anchor 所在行之后。
- 无 anchor → append 到文末并告警。
- 生成失败 → 插入 `<!-- TODO: 生成失败，需重试 xx.png -->`（不插 broken embed）。
- screenshot → 插入 `<!-- 📷 截图：{note} -->` + `![[filename]]`（预埋，等用户补图）。
- 文章已引用过 `![[filename]]` → 跳过（可重复跑，断点续跑）。
