---
# Sample Metadata
platform: <x | threads | jike | xiaohongshu>
type: <viral | personal>
date_collected: <YYYY-MM-DD>
source_url: <if available, otherwise omit>
topic: <e.g., 创业 / AI / 独立开发 / 副业 / 产品设计>

# Engagement (required for viral samples; optional for personal)
engagement:
  likes: <number>
  comments: <number>
  saves: <number, if applicable>
  reposts: <number, if applicable>
  views: <number, if available>
account_followers: <number — needed to compute virality coefficient>
verified_viral: <true | false — true means engagement metrics are confirmed>

# Computed
virality_coefficient: <(likes + comments + saves) / followers, as percentage>
account_baseline_estimate: <user's estimate of "normal" engagement for this account — helps identify outliers>
---

# <Title or first-line of the post>

## 原文 (Full Text)

<Paste the complete post here. For X threads, separate tweets with `---`. For 小红书, keep the title separate from body.>

## 分析 (Why This Worked)

### Hook
- **类型**: <类型>
- **具体手法**: <quote the actual opener and explain the mechanism>

### Structure
- **长度**: <字数>
- **段落布局**: <how the post is organized>
- **节奏**: <sentence rhythm observations>

### Voice
- **人称**: <第一人称 / 第二人称 / 客观>
- **情感强度**: <冷静 / 激动 / 自嘲 / 真诚>
- **语言特征**: <specific stylistic notes>

### Engagement Triggers
- <e.g., "结尾抛了开放问题">
- <e.g., "用了反共识引发争论">
- <e.g., "分享了具体失败案例">

### 不可复制的部分
- <if any — e.g., "作者本身是大V，普通账号即使用同样结构也不会有同样效果">

## 抽象出的模式 (Pattern to Apply)

<One-paragraph distilled lesson — what should this teach the cross-post-adapter? Write it as a rule the generator can follow.>
