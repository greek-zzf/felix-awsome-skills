---
name: wechat-illustrator
description: 给微信公众号文章按内容需要规划和生产配图，使用 Guizang Editorial Magazine × E-ink 或 Swiss International 视觉系统，按需路由到 AI 无字画面、清晰中文 HTML 卡或真实截图，并输出配图清单或将图片按 anchor 插回 Markdown。当用户说公众号配图、微信文章配图、生成配图清单、给文章画插图、做对比图、数据图、流程图、金句卡、Editorial 杂志风或 Swiss Style 公众号图片时使用。
---

# wechat-illustrator · 公众号配图

把一篇文章变成“配好图的 Markdown”或“一份可执行的配图清单”。先判断图片是否有用，再选生产方式和视觉模式。

Guizang 只作为本 skill 的视觉系统。不引入小红书 3:4、Live Photo、视频拼图或社交卡套图范围。

## 决策闸门

每个候选配图点先问：

1. 这张图让读者一眼明白什么？说不出就不配。
2. 哪些字必须清晰显示，哪些应留在正文？
3. 删掉它会不会让文章变难懂？不会就不配。

拿不准时读 `references/ink-principle.md`。

## 生产路由

| 内容 | method | 生产方式 |
|---|---|---|
| 场景 / 概念 / 类比 / 情绪 / 封面原始画面 | `ai` | Guizang Editorial / Swiss 无字 AI 图 |
| 对比 / 清单 / 流程 / 金句 / 数据 | `html-card` | HTML 渲染清晰中文 |
| 真实产品 / UI / 后台 / 聊天 / 数据证据 | `screenshot` | 真截图加框，不伪造 |
| 删掉不影响理解 | — | 不配图 |

需要清晰中文、数字、结构或可核查状态的图，绝不交给 AI 画。路由与 IMAGE-META 规范见 `references/image-type-router.md`。

## 视觉系统

一篇文章只使用一个 `style_mode` + `theme`：

- `editorial`（默认）：Editorial Magazine × E-ink，像 feature story，衬线、纸张、墨洗、ledger、pull quote。
- `swiss`：Swiss International，像 release note / system explainer，无衬线、严格网格、发丝线、单 accent。

两者都可以处理任意主题。根据编辑意图选，不要按内容类别机械映射。具体 palette、结构和身份测试见 `references/visual-system.md`。

## 输出模式

- **清单（默认）**：输出 `{article}_配图清单.md`，逐图给出 role / anchor / method / `style_mode` / `theme` / 规格。
- **插图**：生成所有图，写入 `pic_dir`，按 anchor 插回 Markdown。

```bash
python3 scripts/gen_images.py --list 清单.md --article 文章.md --output-dir images/{slug} --slug {slug}
```

清单是生产脚本的输入；用 `--dry-run` 先校验格式。

## 工作流

1. 读完全文，确认输出模式。根据编辑意图选 `style_mode` 和 `theme`；只有两种模式都合理且选择会明显改变结果时才问用户。
2. 对全文逐点过决策闸门，输出 `seq / role / method / anchor / style_mode / theme`。封面 2.35:1 必配，正文不按字数配图。
3. AI 图读 `references/ai-prompt-cookbook.md`；文字图读 `references/html-card-guide.md`；截图在 `note` 中写清内容、裁切和包装方式。
4. 清单模式到此交付；插图模式运行 `gen_images.py`。
5. 交付前按 `references/qa-checklist.md` 检查信息价值、模式身份、中文清晰度、尺寸和 anchor。

## 按需读取

- `references/ink-principle.md`：判断该不该配图。
- `references/image-type-router.md`：选 method，写 IMAGE-META。
- `references/visual-system.md`：选 Guizang 模式、theme 和卡片结构。
- `references/ai-prompt-cookbook.md`：写无字 AI 图 prompt。
- `references/html-card-guide.md`：写对比 / 清单 / 金句 / 流程 / 数据卡 JSON。
- `references/qa-checklist.md`：交付前自检。

## 铁律

- AI 图绝不带需要阅读的文字；文字、数据、图表和结构走 HTML。
- 不伪造数据、截图、价格、版本、百分比或背书。
- 不为了“更丰富”配装饰图；不加无意义 SVG、blob、贴纸或假网格。
- 同篇不混用 Editorial 与 Swiss，不混用多个 theme。
- Swiss 大标题 / 大数字 weight 不得高于 300；不用衬线、渐变、圆角卡、阴影或多 accent。
- Editorial 必须有纸张 / 墨洗氛围和杂志结构，不能只是米色底 + 宋体标题。
- 封面先生成并作为后续 AI 图 reference；只统一材质、光线和 palette，不复制构图。
- 不修改发布 / R2 链路。
