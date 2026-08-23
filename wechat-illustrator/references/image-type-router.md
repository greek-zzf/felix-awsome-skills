# 图片类型路由器 + IMAGE-META

## 路由表

| 内容性质 | method | 文字 | 默认比例 |
|---|---|---|---|
| 场景 / 概念 / 类比 / 情绪 / 封面原始画面 | `ai` | 绝对无文字 | 封面 2.35:1，正文 16:9 |
| 对比 / 清单 / 流程 / 金句 / 数据 | `html-card` | 清晰中文 | 16:9 / 4:3 |
| 真实产品 / UI / 后台 / 聊天记录 | `screenshot` | 保留原文字 | 原图 / 16:9 包装 |
| 删掉不影响理解 | — | — | 不配图 |

## 共享视觉字段

同篇所有图使用同一组：

- `style_mode`: `editorial`（默认）或 `swiss`。
- `theme`: Editorial 使用 `ink-classic / indigo-porcelain / forest-ink / kraft-paper / dune / midnight-ink`；Swiss 使用 `ikb / lemon-yellow / lemon-green / safety-orange`。

AI 图脚本会按它们选 preset；HTML 卡脚本会按它们选 CSS 模式和 palette。详见 `visual-system.md`。

## 各 method 的边界

### `ai`

只产生无字原始画面。不生成标题、页码、边框、图表、标签和假 UI。先出封面，作为后续 AI 图的视觉 reference。读 `ai-prompt-cookbook.md`。

### `html-card`

需要清晰中文、数字或关系的图全部走这里。支持 `compare / checklist / quote / flow / stat`。读 `html-card-guide.md`。

### `screenshot`

用于可核查证据。脚本只插入占位和指引，不伪造截图。`note` 需说清截什么、哪些信息必须可读，以及包装模式。

## IMAGE-META 字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `seq` | 是 | 整数排序 |
| `filename` | 是 | 输出文件名 |
| `method` | 否 | `ai` / `html-card` / `screenshot`，默认 `ai` |
| `style_mode` | 否 | `editorial`（默认）/ `swiss` |
| `theme` | 否 | 与 `style_mode` 匹配的 theme |
| `is_cover` | 否 | `true` 时放在 frontmatter 后，并作为 AI reference |
| `position` | 否 | `top` 也会放在 frontmatter 后 |
| `anchor` | 正文图是 | 文章中真实、独特的原句 |
| `card_type` | HTML 卡是 | `compare / checklist / quote / flow / stat` |
| `ratio` | 否 | `16:9 / 2.35:1 / 1:1 / 4:3` |
| `note` | 截图是 | 截图和包装指引 |

### AI 封面

````text
<!-- IMAGE-META
seq: 1
filename: 01-cover.png
method: ai
style_mode: editorial
theme: indigo-porcelain
is_cover: true
position: top
ratio: 2.35:1
-->
```
A documentary scene of a solo maker reviewing prototypes at dawn, restrained blue-grey light,
asymmetric negative space, aspect ratio 2.35:1. No text, no letters, no logo.
```
````

### HTML 对比卡

````text
<!-- IMAGE-META
seq: 2
filename: 02-compare.png
method: html-card
style_mode: swiss
theme: ikb
card_type: compare
anchor: 这两条路的差别其实很清楚
ratio: 16:9
-->
```card
{
  "kicker": "COMPARE",
  "title": "两条路，两种结果",
  "head": ["旧方式", "新方式"],
  "rows": [{"left": "先做完", "right": "先验证", "accent": true}]
}
```
````

### 截图占位

```text
<!-- IMAGE-META
seq: 3
filename: 03-review.png
method: screenshot
style_mode: editorial
theme: ink-classic
anchor: 然后我提交了 App Store 审核
note: 截 App Store Connect 等待审核页；状态和日期必须可读；使用纸色 stage、6px 圆角和轻阴影
-->
```

## 插入逻辑

- `is_cover` 或 `position: top` 插在 frontmatter 后。
- 有 `anchor` 就插在该句所在行之后；找不到时 append 文末并告警。
- 生成失败时插入 TODO，不插 broken embed。
- 已引用相同文件名时跳过，可断点续跑。
