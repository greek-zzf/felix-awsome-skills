# HTML 卡片指南（清晰中文图）

写 `method: html-card` 的图时读这里。凡是需要**清晰中文 / 数字 / 结构**的图都走这里，绝不丢给 AI。

渲染引擎：`scripts/render_cards.py`（本机 Chrome 无头截图，零 npm 依赖）。
样式唯一真相：`assets/card-templates/theme.css`（暖色手绘品牌色，与 md2wechat-felix、AI 插画同家族）。

## 5 种卡 + spec 字段

spec 是一个 JSON 对象。所有卡都支持 `kicker`（小标签）、`title`（大标题）、`foot`（页脚）、`ratio`。

### compare —— 对比 / 类比映射 / A vs B
左右两列对照，最适合「餐饮↔产品」这类映射。
```json
{
  "kicker": "类比 · ANALOGY",
  "title": "四种生意 = 四种产品模式",
  "head": ["餐饮", "软件产品"],
  "connector": "=",
  "rows": [
    {"left_label": "高频复购", "left": "奶茶店", "right_label": "每天都打开", "right": "订阅制 App"},
    {"left_label": "走量规模", "left": "团餐宴席", "right_label": "按规模收费", "right": "企业 API", "accent": true}
  ],
  "foot": "文章名 · 配图"
}
```
- `head`：两列表头（可省）。`connector`：中间连接符，默认 `=`。
- 每行 `left`/`right` 是主词，`left_label`/`right_label` 是上方小注（可省）。`accent: true` 高亮该行（橙框）。
- **行数建议 ≤ 4（16:9）**，再多会超出画布被裁。

### checklist —— 编号要点
```json
{
  "kicker": "省钱清单",
  "title": "工具选择 4 原则",
  "items": [
    {"main": "免费够用就别付费", "desc": "省下的每一块都是利润"},
    {"main": "本地优先少依赖云", "desc": "可控、可重复、不被锁定"}
  ]
}
```
- 自动编号 1..n（橙色圆圈）。`main` 必填，`desc` 可省。建议 ≤ 5 条。

### quote —— 金句
```json
{"kicker": "金句", "text": "不要让 AI 先写代码，先让它帮你缩小范围。", "src": "—— 全职出海半年"}
```
- 大号衬线引文 + 橙色引号。`src` 出处可省。文字别太长（≤ 2 行最佳）。

### flow —— 竖向流程 / 步骤
```json
{
  "kicker": "流程 · FLOW",
  "title": "从想法到上线",
  "steps": [
    {"main": "市场调研", "desc": "看竞品、看吐槽、看谁愿意付钱"},
    {"main": "上线收钱", "desc": "先验证有人买，再谈打磨"}
  ]
}
```
- 鼠尾草绿圆点 + 连接竖线。`main` 必填，`desc` 可省。建议 ≤ 5 步。

### stat —— 大数字
```json
{
  "kicker": "半年成绩单",
  "title": "全职出海半年",
  "stats": [
    {"num": "1000", "unit": "元", "lbl": "总收入", "sub": "是的，就一千块"},
    {"num": "6", "unit": "个", "lbl": "上线产品", "sub": "大多没人用"}
  ]
}
```
- `num` 大号橙字，`unit` 小单位，`lbl` 标签，`sub` 补充（可省）。建议 **1–4 个**（横向并排，再多会挤）。

## 品牌色 token（唯一真相，勿改）

| 角色 | 变量 | 值 |
|---|---|---|
| 背景 奶油米 | `--bg` | `#F5EFE0` |
| 文字 深棕 | `--ink` | `#4A3728` |
| 主色 暖橙 | `--orange` | `#E8985A` |
| 点缀 鼠尾草绿 | `--sage` | `#87A878` |
| 辅助 砖红 | `--brick` | `#C76E3A` |
| 弱色 浅棕灰 | `--muted` | `#8C7B6E` |

只用这套色，不发明新配色、不加纯装饰 SVG。要改风格 → 改 `theme.css`（会影响所有卡，慎改）。

## 字体栈（macOS 原生，零安装，无 tofu）
- 标题：`"Songti SC","STSong",serif`（杂志衬线感）
- 正文：`-apple-system,"PingFang SC",sans-serif`（对齐文章主题）

## 尺寸 / 比例

| ratio | 逻辑尺寸 | 出图（@2x retina）| 用途 |
|---|---|---|---|
| `16:9`（默认）| 1920×1080 | 3840×2160 | 正文卡 |
| `2.35:1` | 2350×1000 | 4700×2000 | 卡片做封面（与 AI 封面同比例）|
| `1:1` | 1080×1080 | 2160×2160 | 方图 |
| `4:3` | 1600×1200 | 3200×2400 | 偶尔用 |

卡片 `box-sizing:border-box; overflow:hidden`——内容超出会被**裁切**，所以宁可精简文案，别硬塞。

## 渲染命令

正常流程由 `gen_images.py` 从配图清单自动调用，不必手动。手动出单张卡时：
```bash
# 用 JSON 文件
python3 scripts/render_cards.py --type compare --spec card.json --out /abs/out.png
# 内联 JSON
python3 scripts/render_cards.py --type quote --spec-json '{"text":"...","src":"—— Felix"}' --out /abs/q.png
# 出一套 5 种卡示例，快速看风格
python3 scripts/render_cards.py --demo --out-dir /tmp/wxi-demo
```
底层是本机 Chrome 无头截图（`--headless=new --force-device-scale-factor=2`）。

## 排错

- **方块/tofu**：理论上 macOS 自带 Songti SC + PingFang SC，不会缺字。若出现方块，检查 `theme.css` 字体名是否被改。
- **内容被裁**：行数/字数太多超出画布。先**精简文案或拆成两张**，别把字号缩到读不清。compare ≤4 行 / checklist ≤5 条 / flow ≤5 步 / stat ≤4 个。
- **找不到 Chrome**：装 Google Chrome，或设 `CHROME_BIN` 指向浏览器可执行文件。
- **尺寸校验**：`sips -g pixelWidth -g pixelHeight out.png`——应为逻辑尺寸的 2 倍。
- **JSON 报错**：清单里 ```` ```card ```` 块必须是合法 JSON（注意逗号、引号、布尔用 `true` 不带引号）。`gen_images.py --dry-run` 会先校验。
