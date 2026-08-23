# 《App 下载破 13000，广告收入过 100 美金，但 App 一分钱没赚》配图清单

- `style_mode`: **swiss**（全篇统一）
- `theme`: **ikb**（全篇统一，唯一 accent）
- 文章已内含 2 张真实后台截图（App Store 数据、Adsterra 余额），属 `screenshot` 证据类，保留不动、不重复规划。

## 规划表

| seq | role | 这张图让读者一眼明白什么 | method | anchor |
|---:|---|---|---|---|
| 1 | 封面 | 装的人很多，收的钱是空的 | ai / 2.35:1 | 文章顶部 |
| 2 | 三行数字成绩单 | 两个数涨了十倍，第三个数是 0 | html-card / stat | `**下载量最猛的那一端，恰恰是一分钱都没赚到的那一端。**` |
| 3 | 开店 vs 发传单 | 单条成本趋零后，策略为什么整个反过来 | html-card / compare | `> 而 AI 生成视频，像**发传单**。一张不要钱，那我根本不需要每张都被人捡起来看。` |
| 4 | 核心主张金句 | 全文最想被记住的一句 | html-card / quote | `> **我不需要爆款，我只需要持续地往外撒入口和链接。**` |
| 5 | 流量链路 | 四段流量是怎么一环扣一环的 | html-card / flow | `**短视频带流量和外链 → 推高网站 SEO → 网站自然搜索涨 → 网站导流去 App → 同时 App Store 搜索自己也在进量。**` |
| 6 | 三条经验 | 读者能带走的三件事 | html-card / checklist | `如果你也在做自己的产品，我这两个月踩出来的三条，可能对你有用：` |

## 已砍掉的候选（决策闸门未通过）

| 候选 | 砍掉理由 |
|---|---|
| 账单对比表配图 | 正文已有 markdown 表格，图是纯重复，删了不影响理解 |
| 买断 vs 订阅对比卡 | 正文两行加粗已讲清取舍，再画一张是浪费墨水 |
| 「桌面 icon vs 浏览器标签页」对比 | 一句话就说清了，不值一张图 |
| 美国用户占比数据图 | 手上没有可核查的精确占比，**不伪造数据**，宁可不配 |

## 出图后的手动调整（重跑需重做）

seq 4 金句卡与正文那句 `> **我不需要爆款，我只需要持续地往外撒入口和链接。**` 内容完全重复且紧挨着，
已在 `songless-m3-配图版.md` 里删掉文字版 blockquote，由卡片承载。源文件 `_viral.md` 保留原句作为文字母版。

---

<!-- IMAGE-META
seq: 1
filename: 01-cover.png
method: ai
style_mode: swiss
theme: ikb
is_cover: true
position: top
ratio: 2.35:1
-->
```
A precision studio object study: a tall dense column of many identical small matte blocks stacked
on an off-white surface, and beside it one shallow empty metal tray catching light. A single thin
International Klein Blue line runs along the base linking the full stack to the empty tray.
Orthographic near-elevation view, strict geometric alignment, off-white black and grey materials
with one blue accent, high-key controlled studio light, straight edges, generous asymmetric
negative space on the right, evidence-like clarity. Aspect ratio 2.35:1.
No text, no letters, no logo, no fake UI, no charts.
```

<!-- IMAGE-META
seq: 2
filename: 02-scorecard.png
method: html-card
style_mode: swiss
theme: ikb
card_type: stat
anchor: **下载量最猛的那一端，恰恰是一分钱都没赚到的那一端。**
ratio: 16:9
-->
```card
{
  "kicker": "REPORT · 2 MONTHS",
  "title": "两个月成绩单",
  "stats": [
    {"num": "13000", "unit": "+", "lbl": "iOS 累计下载", "sub": "上月还是 2070"},
    {"num": "100", "unit": "+ 美金", "lbl": "网站广告收入", "sub": "后台累计余额"},
    {"num": "0", "unit": "", "lbl": "App 收入", "sub": "两个月没动过"}
  ],
  "foot": "前两个数翻了十倍，第三个数一动没动"
}
```

<!-- IMAGE-META
seq: 3
filename: 03-cost-model.png
method: html-card
style_mode: swiss
theme: ikb
card_type: compare
anchor: > 而 AI 生成视频，像**发传单**。一张不要钱，那我根本不需要每张都被人捡起来看。
ratio: 16:9
-->
```card
{
  "kicker": "COMPARE",
  "title": "成本趋零，策略就反过来了",
  "head": ["开店 · 传统做号", "发传单 · AI 生成"],
  "connector": "vs",
  "rows": [
    {"left_label": "单条成本", "left": "选址装修囤货，很高", "right_label": "单条成本", "right": "不出镜不剪辑，趋近于零"},
    {"left_label": "不爆的后果", "left": "直接亏本", "right_label": "不爆的后果", "right": "没有损失，明天再发", "accent": true},
    {"left_label": "策略", "left": "必须押旺铺，赌爆款", "right_label": "策略", "right": "持续撒入口，赌覆盖"}
  ],
  "foot": "爆了是意外之喜，不爆这笔账依然是正的"
}
```

<!-- IMAGE-META
seq: 4
filename: 04-quote.png
method: html-card
style_mode: swiss
theme: ikb
card_type: quote
anchor: > **我不需要爆款，我只需要持续地往外撒入口和链接。**
ratio: 16:9
-->
```card
{
  "kicker": "QUOTE",
  "text": "我不需要爆款，我只需要持续地往外撒入口和链接。",
  "src": "—— Songless 复盘 · 第三个月"
}
```

<!-- IMAGE-META
seq: 5
filename: 05-funnel.png
method: html-card
style_mode: swiss
theme: ikb
card_type: flow
anchor: **短视频带流量和外链 → 推高网站 SEO → 网站自然搜索涨 → 网站导流去 App → 同时 App Store 搜索自己也在进量。**
ratio: 16:9
-->
```card
{
  "kicker": "FLOW",
  "title": "13000 次下载是怎么来的",
  "steps": [
    {"main": "短视频", "desc": "TikTok / YouTube，AI 生成，播放很少"},
    {"main": "流量 + 外链", "desc": "精准转化，且是高权重平台的免费正规外链"},
    {"main": "网站 SEO 上升", "desc": "自然搜索流量跟着涨"},
    {"main": "App 下载", "desc": "网站把人导过去"}
  ],
  "foot": "同时 App Store 自然搜索在独立进量 —— 这条最慢，但最稳"
}
```

<!-- IMAGE-META
seq: 6
filename: 06-takeaways.png
method: html-card
style_mode: swiss
theme: ikb
card_type: checklist
anchor: 如果你也在做自己的产品，我这两个月踩出来的三条，可能对你有用：
ratio: 16:9
-->
```card
{
  "kicker": "CHECKLIST",
  "title": "两个月踩出来的三条",
  "items": [
    {"main": "成本趋零时，别赌爆款，赌覆盖", "desc": "AI 的价值不是让你更容易爆，是让「不爆」不再是损失"},
    {"main": "别为眼前那点钱，牺牲归因能力", "desc": "广告位堵满，就再也分不清涨跌是产品还是广告的锅"},
    {"main": "流量和收入是两件事", "desc": "把人弄来有方法论；让人掏钱是另一道题"}
  ],
  "foot": "早期最值钱的不是收入，是干净的因果关系"
}
```
