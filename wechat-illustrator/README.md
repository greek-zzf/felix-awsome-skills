# wechat-illustrator · 公众号配图 skill

给微信公众号文章配图。核心不是给文章塞图，而是**让每张图都为读者的理解服务**——
按内容选最合适的生产方式，要么直接把图插进文章，要么产出一份配图清单。

## 为什么有这个 skill

之前「公众号生图」的能力埋在 `viral-article-structure` 的 Phase C 里，有三个硬伤：

1. **没有指导原则**——配图全凭感觉，「该不该配、配什么」没有北极星。
2. **生产方式单一**——所有图都丢给 AI 扩散生成。但 **AI 画不出清晰中文**，于是对比/数据/清单类图
   要么变成鬼画符（看 `images/勇哥说餐饮/03-category.png` 那张涂鸦「文字」），要么靠「干脆不写字」绕过，信息被牺牲。
3. **配图逻辑反墨水原则**——「每 800–1000 字配一张」是按节奏堆装饰图，不是按信息需要配图。

这个 skill 把配图能力抽出来独立，解决这三件事。

## 三个核心设计

1. **墨水原则（数据墨水比，Tufte 1983）**：删了不影响理解的图就别配；要配就用最省墨水的方式画清楚。
2. **图片类型路由器**（借鉴 `guizang-social-card-skill` 的「内容定生产方式」）：
   - 无文字的场景/概念/类比/情绪/封面 → **Guizang Editorial / Swiss AI 画面**
   - 需要清晰中文的对比/清单/流程/金句/数据 → **HTML→PNG 卡片**（根治鬼画符）
   - 真实 UI/后台证据 → **截图加框**
   - 删了不变难懂 → **不配**
3. **风格统一**：每篇选 Editorial Magazine × E-ink 或 Swiss International，AI 图、HTML 卡和截图包装共享同一 `style_mode` + `theme`。

## 装了什么

```
wechat-illustrator/
├── SKILL.md                      # 瘦路由：墨水原则 + 类型路由表 + 两种模式 + 工作流
├── README.md                     # 本文件
├── references/                   # 按需加载，不预读
│   ├── ink-principle.md          # 数据墨水比 + 决策三问 + 反模式
│   ├── image-type-router.md      # 类型→生产方式 + IMAGE-META 规范
│   ├── visual-system.md          # Guizang 双视觉模式 + theme + 身份自检
│   ├── ai-prompt-cookbook.md     # Editorial / Swiss preset + 无文字铁律
│   ├── html-card-guide.md        # 5 种卡字段 + 双模式 + 尺寸 + 排错
│   └── qa-checklist.md           # 交付前自检
├── assets/card-templates/
│   ├── theme.css                 # Guizang Editorial / Swiss 双视觉系统
│   └── compare.html              # 对比卡参考 / 渲染验证 fixture
└── scripts/
    ├── render_cards.py           # 卡片 spec → PNG（本机 Chrome 无头，零 npm 依赖）
    └── gen_images.py             # 配图清单 → 出图 → 插文（总调度）
```

## 怎么用

### 两种输出模式

- **模式①「插图」**：生产所有图 → 按 anchor 自动插进文章。
- **模式②「清单」**（默认）：只产出 `{文章名}_配图清单.md`，用户自己决定何时出图。

清单文件就是模式①的输入。先产清单，确认无误后跑脚本插图。

### 命令

```bash
# 先干跑，校验清单格式（不出图、不改文章）
python3 scripts/gen_images.py --list 配图清单.md --article 文章.md \
    --output-dir images/{slug} --slug {slug} --dry-run

# 实际出图 + 插文（模式①）
python3 scripts/gen_images.py --list 配图清单.md --article 文章.md \
    --output-dir images/{slug} --slug {slug}

# 手动出单张卡片
python3 scripts/render_cards.py --type compare --spec card.json --out /abs/out.png

# 出一套 5 种卡示例，快速看风格
python3 scripts/render_cards.py --demo --out-dir /tmp/wxi-demo
```

> 脚本路径相对于本 skill 根目录。

## 依赖

- **Python 3**（标准库，无第三方包）。
- **本机 Google Chrome**（HTML 卡片无头截图用；缺则设 `CHROME_BIN`）。
- **Codex CLI**（仅 `method: ai` 的 AI 插画用；只做卡片/截图不需要）。

不依赖 npm / Node / Playwright。

## 与其他 skill 的关系

- `viral-article-structure`：改写爆款结构，其 Phase C「配图」调用本 skill。
- `guizang-social-card-skill`：本 skill 吸收其 Editorial / Swiss 视觉原则，但不引入小红书、Live Photo 和社交卡产品范围。
- `md2wechat-felix`：把配好图的 Markdown 转成公众号 HTML。
- 本 skill **不碰发布 / R2 上传链路**（那是 md2wechat-felix 的下游）。
