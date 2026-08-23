# AI 图 Prompt Cookbook（Guizang 双模式）

写 `method: ai` 时读这里。AI 只用于无文字的场景、概念、类比、情绪和封面原始画面。

`gen_images.py` 会按 IMAGE-META 的 `style_mode` 自动前置 Guizang preset，并把 `theme` 作为 palette direction。prompt 本身只写画面内容。

## 共同铁律

- 不要求模型画标题、中文、标签、页码、图表、水印或 UI。
- 如果 prompt 出现 `label / text / chart / table / UI copy / 标签 / 表格`，停下并改用 `html-card` 或 `screenshot`。
- 用具体人物、动作、物件、空间和光线表达抽象概念。
- 画面是素材，不是带字海报。结尾保留 `no text, no letters, no logo`。

## `editorial`

适合故事、反思、文化、人物、创作者复盘以及想做成杂志 feature 的科技内容。

构图词：`documentary editorial scene`、`asymmetrical focal balance`、`purposeful negative space`、`tactile paper grain`、`subtle ink wash`、`restrained light`。

```text
A documentary editorial scene: <谁> in <具体场所> doing <动作>, with <关键物件> carrying
the metaphor. Restrained <光线>, asymmetrical focal balance, a calm low-detail area for article
cropping, tactile paper and subtle ink atmosphere. Aspect ratio <比例>. No text, no letters, no logo.
```

左右类比可用 diptych，但只用物件和动作建立关系，不画等号和标签。

## `swiss`

适合工具、工程、系统、产品概念的无字 keyshot。真实 UI、产品状态和数据仍必须使用真截图。

构图词：`precision studio object study`、`orthographic`、`strict geometric alignment`、`off-white black grey`、`one accent`、`high-key`、`straight edges`。

```text
A precision studio object study of <具体物件 / 无字概念装置>. Orthographic and strictly aligned,
off-white black and grey materials with one <theme> accent, high-key controlled light, straight edges,
large asymmetric negative space, evidence-like clarity. Aspect ratio <比例>. No text, no letters,
no logo, no fake UI.
```

## 封面与正文一致性

- 先生成封面；脚本把它作为后续 AI 图 reference。
- 同篇的每个 IMAGE-META 使用同一 `style_mode` + `theme`。
- reference 只用来统一光线、色彩和材质，不复制封面构图。

## IMAGE-META

```text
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
