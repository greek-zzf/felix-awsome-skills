# AI 插画 Prompt Cookbook（暖色手绘家族风）

写 `method: ai` 的图时读这里。AI 插画只用于**无文字**的场景/概念/类比/情绪/封面。

## 锁死的家族风 preset（每条 prompt 前置）

`gen_images.py` 会自动在每条 AI prompt 前面加上这段（已含，写 prompt 时不必重复手写）：

```
Warm hand-drawn editorial illustration, soft gouache & colored-pencil texture,
cozy muted palette (terracotta #C76E3A, cream #F5EFE0, soft teal/sage #87A878,
warm orange #E8985A, deep brown ink #4A3728), gentle warm lighting, friendly tone,
clean composition, no text.
```

这套色与 `assets/card-templates/theme.css`、文章 HTML 完全同源——让 AI 插画 / HTML 卡 / 文章三者一个家族。
你写的 prompt 只需补**画面内容**（画什么场景、什么对照、什么情绪），画风交给 preset。

## 无文字铁律（最重要）

- **AI 图里不出现任何要"读"的文字**：标题、标签、UI 文案、菜单字、水印，全都不要。
- 扩散模型画不出可靠中文——硬塞文字 = 鬼画符（血的教训：`03-category.png` 因为 prompt 写了
  `minimal tiny labels`，那张「四种生意对照」被画成一堆涂鸦）。
- **自检**：如果你正想在 AI prompt 里写 "label / text / chart / 文字 / 标签 / 表格 / minimal text"
  —— 停。这张图属于 `html-card`，不属于 AI。回 `image-type-router.md` 重新选。
- prompt 结尾统一写 `no text`（preset 已带），别再写 "minimal text"（那是 03-category 翻车的原因）。

## Felix 的招牌：左右对照 diptych

Felix 的类比文（餐饮↔产品、旧↔新）最常用**左右对照分屏**：左边一个具象场景，右边同构的另一场景，
中间一条手绘虚线 / 等号 / 小物件桥接，暗示「这俩是一回事」。无文字也能讲清类比。

## Role 模板（补在 preset 之后）

### 封面（2.35:1，必配）
点题的一张。把文章核心隐喻画成一个温暖的画面或左右对照。
```
A wide diptych: on the LEFT <具象场景 A>; on the RIGHT the SAME thing reimagined as
<对应场景 B>. A subtle hand-drawn dotted line bridges the two halves, showing they mirror
each other. Mood: <一句情绪>. Aspect ratio 2.35:1.
```

### 类比对照（16:9，正文主力）
```
A split scene: on the LEFT <场景 A，具体动作/物件>; on the RIGHT the SAME idea as
<场景 B>. A small <桥接物，如 magnifying glass / piggy-bank / equals sign> sits between
them. Aspect ratio 16:9.
```

### 单场景 / 叙事（16:9）
没有对照、只需要一个画面承载情绪或动作时：
```
<一个具体场景：谁、在哪、在做什么、什么光线、什么心情>. Clean composition. Aspect ratio 16:9.
```

### 情绪 / 氛围（16:9 或 2.35:1）
抽象感受可视化（孤独、专注、释然、忙乱）：
```
A quiet/cozy/tense scene conveying <情绪>: <用具体物件和光线表达，不要抽象符号>.
Aspect ratio 16:9.
```

## 写 prompt 的几条手感

- **具体 > 抽象**：写「一个人坐在街角小马扎上，盯着隔壁店看了三天」，不要写「市场调研的概念」。
- **用物件讲意思**：储值卡=锁客、放大镜=被搜到、存钱罐=现金流。物件比文字可靠。
- **英文写 prompt**：扩散模型对英文响应更稳；中文说明留给 `note` 给人看。
- **每张图独立成句**：画面、对照、桥接、比例，四件事说清就够。
- **封面先生成**：`gen_images.py` 会把封面当 `-i` reference 喂给后续图，统一画风——所以封面要够代表整篇调性。

## IMAGE-META（ai）写法
见 `image-type-router.md` 的「示例：AI 封面」。要点：`method: ai`、紧跟一个纯文本 prompt 代码块、
封面加 `is_cover: true` + `position: top` + `ratio: 2.35:1`、正文图给 `anchor`。
