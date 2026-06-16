---
name: wechat-illustrator
description: 给微信公众号文章配图——按内容选生产方式（AI 暖色手绘插画 / 清晰中文 HTML 卡片 / 截图），输出「直接插好图的文章」或「一份配图清单」。当用户说「给这篇文章配图」「公众号生图」「微信文章配图」「生成配图清单」「给文章画插图」「做对比图/数据图/金句卡」时使用。遵循数据墨水比原则：图为内容服务，不堆装饰图。
---

# wechat-illustrator · 公众号配图

把一篇文章变成「配好图的文章」或「一份配图清单」。核心不是给文章塞图，而是**让每张图都为读者的理解和阅读体验服务**。

脚本在本 skill 的 `scripts/`，模板在 `assets/`，详细规则按需读 `references/`（不要预读，用到再读）。

## 北极星：数据墨水比（墨水原则）

> 图表里每一滴墨水都要为传达信息服务，删了不丢信息的装饰墨水就去掉。 —— Edward Tufte

推广到配图：**每张图都要为理解服务；删了不影响理解的图，就别配；按内容选最合适的生产方式。**

每个候选配图点，先跑**决策三问**：

1. 这张图让读者**一眼明白什么**？（说不出来 → 不配）
2. 哪些字**必须大且清晰**、哪些属于正文**不该进图**？
3. **删掉这张图，文章会变难懂吗**？不会 → 不配。

（详解、来源、反模式见 `references/ink-principle.md`）

## 引擎：图片类型路由器

每个通过三问的点，按「它要传达什么」选生产方式：

| 内容性质 | 生产方式 | 文字 | 工具 |
|---|---|---|---|
| 场景 / 概念 / 类比 / 情绪 / 氛围 / 叙事封面 | **AI 暖色手绘插画** | **铁律：无文字**（字进正文/图注）| `scripts/gen_images.py`（method: ai）|
| 对比 / 清单 / 流程 / 金句 / 数据 | **HTML→PNG 卡片**（清晰中文）| 清晰中文 | `scripts/render_cards.py`（method: html-card）|
| 真实产品 / UI / 后台证据 | **截图加框** | 保留原文字 | 手动截图（清单给指引，method: screenshot）|
| 删了文章不会变难懂 | **不配图** | — | — |

⚠️ AI 扩散模型画不出清晰中文（会变鬼画符）。**凡是需要清晰中文/数据/结构的图，一律走 HTML 卡片，绝不丢给 AI 画。** 这是本 skill 存在的首要原因。

（路由细则 + IMAGE-META 规范见 `references/image-type-router.md`）

## 两种输出模式（intake 时问一次）

- **模式①「插图」**：生产所有图 → 按 anchor 自动插进文章（写 `pic_dir`、插 `![[xx.png]]`）。
  跑 `python3 scripts/gen_images.py --list 清单.md --article 文章.md --output-dir images/{slug} --slug {slug}`
- **模式②「清单」**（默认）：只产出 `{文章名}_配图清单.md`，逐图给 role / anchor / 生产方式 / 规格（AI prompt 或卡片 JSON 或截图指引）。用户自己决定何时出图。

清单文件本身就是模式①的输入——先产清单，确认无误后跑 `gen_images.py` 即可插图。

## 工作流

### 1. Intake
读文章。确认**输出模式**（清单 / 直接插图）。确认**风格**（默认暖色手绘编辑风，与 md2wechat-felix 同家族）。

### 2. 按 role 规划（墨水闸门）
抽全文要点，**逐点跑决策三问 + 路由器**。
- **封面（2.35:1）是唯一必配**。
- 正文图**按需配，不按字数节奏堆**（废掉「每 800 字一张」这种装饰逻辑）。
- 产出一份精简规划表给用户看：seq / role / 生产方式 / anchor。

### 3. 生产
按路由器分派：
- AI 图 → 写短 prompt（读 `references/ai-prompt-cookbook.md`，前置家族风 preset，**无文字铁律**）。
- 文字图 → 写卡片 JSON（读 `references/html-card-guide.md`，选 compare/checklist/quote/flow/stat）。
- 截图 → 在清单里写清楚截什么、怎么加框。

模式② 到此把清单写成文件交付；模式① 继续跑 `gen_images.py`。

### 4. QA
交付前跑 `references/qa-checklist.md`：墨水自检、无文字铁律、中文清晰无 tofu、尺寸、风格一致。

### 5. 交付
- 模式①：封面 inline 展示给用户看 + 一句话说明改了哪些。
- 模式②：给出 `_配图清单.md` 路径 + 一句话说明怎么跑 `gen_images.py`。

## 何时读哪个 reference（按需，别预读）

- `references/ink-principle.md` —— 拿不准「该不该配、配什么」时。
- `references/image-type-router.md` —— 给某个点定生产方式、写 IMAGE-META。
- `references/ai-prompt-cookbook.md` —— 写 AI 插画 prompt。
- `references/html-card-guide.md` —— 做对比/清单/金句/流程/数据卡（品牌色、字号、尺寸、渲染、排错）。
- `references/qa-checklist.md` —— 交付前自检。

## 铁律

- **AI 图绝不带文字**——文字进正文或图注。需要文字的图一律走 HTML 卡片。
- **按信息需要配图，不按字数节奏堆装饰图。**封面必配，正文图删了不变难懂就别配。
- **不伪造**数据、截图、百分比、背书。
- 卡片只用品牌色（见 `references/html-card-guide.md`），不发明新配色、不加纯装饰 SVG（圆点、blob、假网格）。
- 风格统一：AI 插画 / HTML 卡 / 文章 HTML 三者同一暖色手绘家族。
- 不动发布 / R2 链路（那是 md2wechat-felix 的事）。
