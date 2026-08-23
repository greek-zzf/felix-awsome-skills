# Guizang 视觉系统（公众号横图版）

在同一篇文章中只选一种 `style_mode` 和一个 `theme`。风格是表达立场，不是内容分类。

## 模式选择

### `editorial` · Editorial Magazine × E-ink

想让文章像一篇缓慢、克制、经过编辑的 feature story 时使用。叙事、思考、复盘、人文和产品文都可以用。

- 宋体 / 衬线标题与正文，安静的无衬线工具字。
- 大字较轻：标题约 500 weight，宽字距；不用 700–900 粗黑标题。
- 背景必须有纸张颗粒 / 墨洗氛围，不能只是一块米色。
- 使用 ledger、marginalia、pull quote、大图井和细规则线。
- 留白必须有意义；不加 blob、贴纸、假网格和无意义圆形。

Theme：

- `ink-classic`：默认，AI / 商业 / 产品思考。
- `indigo-porcelain`：科技、研究、数据。
- `forest-ink`：自然、户外、生活方式。
- `kraft-paper`：记忆、手作、创作者日志。
- `dune`：设计、物件研究、作品集。
- `midnight-ink`：唯一深色 Editorial，仅用于夜景、影像、游戏等源素材已经偏暗的内容。

### `swiss` · Swiss International

想让文章像一份工程笔记、发布说明或系统解释时使用。

- Inter / Helvetica / 无衬线中文，严格左对齐，非对称网格。
- “越大越轻”：巨大数字和标题 200–300 weight，小标签可更重。
- 黑白灰 + 一个高饱和 accent；同篇不混用 accent。
- 直边、发丝线、纯色块；不用渐变、圆角卡片、阴影、玻璃拟态或衬线字。
- 图片和截图是证据块，不是装饰。

Theme：`ikb`（默认）、`lemon-yellow`、`lemon-green`、`safety-orange`。

## 横图中的结构映射

| card_type | Editorial | Swiss |
|---|---|---|
| `compare` | 杂志 ledger / 左右张力 | 直角 matrix / accent 行 |
| `checklist` | 衬线序号 + 分隔线 | 色块编号 + 网格行 |
| `quote` | 大号 pull quote + 来源栏 | 轻字重 statement + 发丝线 |
| `flow` | 编辑时间线 | 工程 pipeline |
| `stat` | 成绩单 / 账本 | KPI tower / 大数字 |

## AI 图与 HTML 图如何同系统

- AI 只生成原始画面，不生成标题、边框、页码、标签、图表或假 UI。
- Editorial AI 图使用克制纪实 / 概念编辑图方向：触感纸纹、轻墨洗、非对称主体、有目的留白。
- Swiss AI 图是清晰的物件 / 概念 keyshot：正交感、直边、高调摄影、黑白灰 + 单 accent。真实产品 / UI 仍优先截图。
- 一篇内的 AI 图、HTML 卡和截图包装必须共享 `style_mode` + `theme`。

## 截图和照片

- UI / 后台 / 代码截图必须 `contain`，保留文字，不拉伸。
- Swiss：直角、无阴影、灰白 stage。Editorial：6–14px 小圆角、纸色 stage、可用轻阴影。
- 文字压在照片上时，先找低细节安全区；不跨脸、手、产品或关键 UI。优先换图 / 移字，不默认加全图黑蒙版。

## 身份自检

Editorial 必须同时有：纸张 / 墨洗氛围层、衬线标题、至少一种杂志结构。

Swiss 必须同时有：大字重 ≤300、无衬线字、发丝线 / 网格分隔、仅一个 accent。
