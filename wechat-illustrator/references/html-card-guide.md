# HTML 卡片指南

需要清晰中文、数字和结构的图使用 `scripts/render_cards.py`。样式真相在 `assets/card-templates/theme.css`。

## 视觉字段

spec 可直接携带：

```json
{"style_mode":"editorial", "theme":"ink-classic", "ratio":"16:9"}
```

- `editorial` themes: `ink-classic / indigo-porcelain / forest-ink / kraft-paper / dune / midnight-ink`。
- `swiss` themes: `ikb / lemon-yellow / lemon-green / safety-orange`。
- 若 spec 未写，`gen_images.py` 会把 IMAGE-META 的值传入。默认是 `editorial + ink-classic`。

视觉身份、palette 选择与反模式见 `visual-system.md`。

## 卡片类型

全部支持 `kicker`、`title`、`foot`、`ratio`、`style_mode`、`theme`。

### `compare`

```json
{
  "kicker":"COMPARE", "title":"四种生意 = 四种产品模式",
  "head":["餐饮","软件产品"], "connector":"=",
  "rows":[
    {"left_label":"高频复购", "left":"奶茶店", "right_label":"每天打开", "right":"订阅制 App"},
    {"left":"团餐宴席", "right":"企业 API", "accent":true}
  ]
}
```

16:9 建议不超过 4 行。

### `checklist`

```json
{"kicker":"CHECKLIST", "title":"工具选择 4 原则", "items":[{"main":"免费够用就别付费", "desc":"省下的每一块都是利润"}]}
```

建议不超过 5 条。

### `quote`

```json
{"kicker":"QUOTE", "text":"不要让 AI 先写代码，先让它帮你缩小范围。", "src":"—— 全职出海半年"}
```

文字优先控制在 2–3 行。

### `flow`

```json
{"kicker":"FLOW", "title":"从想法到上线", "steps":[{"main":"市场调研", "desc":"看竞品、吐槽和付费意愿"}]}
```

建议不超过 5 步。

### `stat`

```json
{"kicker":"REPORT", "title":"半年成绩单", "stats":[{"num":"1000", "unit":"元", "lbl":"总收入", "sub":"真实结果"}]}
```

建议 1–4 个数字。数据必须来自文章或真实证据。

## 尺寸

| ratio | 逻辑尺寸 | @2x 输出 |
|---|---:|---:|
| `16:9` | 1920×1080 | 3840×2160 |
| `2.35:1` | 2350×1000 | 4700×2000 |
| `1:1` | 1080×1080 | 2160×2160 |
| `4:3` | 1600×1200 | 3200×2400 |

## 命令

```bash
python3 scripts/render_cards.py --type compare --spec card.json --out /abs/out.png
python3 scripts/render_cards.py --type quote --spec-json '{"style_mode":"swiss","theme":"ikb","text":"..."}' --out /abs/q.png
python3 scripts/render_cards.py --demo --out-dir /tmp/wxi-demo
```

## 排错

- 裁切：先精简或拆图，不要把正文缩到移动端不可读。
- tofu：检查 Noto / Songti / PingFang 字体是否可用。
- theme 报错：Editorial 和 Swiss 的 theme 不能交叉使用。
- 尺寸：用 `sips -g pixelWidth -g pixelHeight out.png` 核对。
- 渲染器：需要 Chrome；可用 `CHROME_BIN` 指定路径。
