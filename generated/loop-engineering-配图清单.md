# 《从打车到 AI Agent，一个循环讲清 Loop Engineering》配图清单

## 规划表

| seq | role | method | anchor |
|---:|---|---|---|
| 1 | 封面：把出行循环和 Agent 循环放到同一张图里 | html-card / compare | 文章顶部 |
| 2 | 解释“失败不是失败，而是一轮循环” | html-card / checklist | `注意，这不是一次「失败」。这是完成了**一轮循环**：` |
| 3 | 把生活出行映射到 AI Agent 执行任务 | html-card / compare | `现在把「我」换成一个 **AI Agent**...` |
| 4 | 强化 Prompt Engineering 和 Loop Engineering 的核心区别 | html-card / quote | `Prompt Engineering 是告诉 AI 说什么...` |
| 5 | 总结 Loop Engineering 要设计的 5 个关键点 | html-card / checklist | `展开说，就是设计这个循环的每个环节。还是用去公园这个例子：` |

<!-- IMAGE-META
seq: 1
filename: 01-cover.png
method: html-card
card_type: compare
is_cover: true
position: top
ratio: 2.35:1
-->
```card
{
  "kicker": "封面 · LOOP ENGINEERING",
  "title": "从打车到 AI Agent：一个循环讲清 Loop Engineering",
  "head": ["生活出行", "AI Agent"],
  "connector": "=",
  "rows": [
    {
      "left_label": "打不到车",
      "left": "发现原计划走不通",
      "right_label": "工具失败",
      "right": "读结果，判断不成立"
    },
    {
      "left_label": "换骑车 / 地铁",
      "left": "根据新位置换方案",
      "right_label": "策略调整",
      "right": "换路径、重试、换工具",
      "accent": true
    },
    {
      "left_label": "到达深圳湾",
      "left": "目标完成，循环终止",
      "right_label": "任务完成",
      "right": "验收通过，停止执行"
    }
  ],
  "foot": "Plan → Act → Observe → Evaluate → Adjust"
}
```

<!-- IMAGE-META
seq: 2
filename: 02-loop-flow.png
method: html-card
card_type: checklist
anchor: 注意，这不是一次「失败」。这是完成了**一轮循环**：
-->
```card
{
  "kicker": "循环 · LOOP",
  "title": "一轮循环长什么样",
  "items": [
    {
      "main": "规划 Plan",
      "desc": "先选一个可执行方案"
    },
    {
      "main": "执行 Act",
      "desc": "真正下单，让方案进入现实"
    },
    {
      "main": "观察 Observe",
      "desc": "看有没有接单、还要等多久"
    },
    {
      "main": "评估 Evaluate",
      "desc": "判断这条路是否还划算"
    },
    {
      "main": "调整或退出 Adjust / Exit",
      "desc": "没完成就换方案；完成了就停止"
    }
  ],
  "foot": "失败不是终点，而是下一轮输入"
}
```

<!-- IMAGE-META
seq: 3
filename: 03-agent-map.png
method: html-card
card_type: compare
anchor: 现在把「我」换成一个 **AI Agent**，把「去深圳湾公园」换成「帮用户完成一个任务」——逻辑完全一样。
-->
```card
{
  "kicker": "类比 · ANALOGY",
  "title": "去公园 = AI Agent 做任务",
  "head": ["我去公园", "AI Agent 做任务"],
  "connector": "=",
  "rows": [
    {
      "left_label": "目标",
      "left": "到深圳湾公园",
      "right_label": "目标",
      "right": "完成用户指令"
    },
    {
      "left_label": "规划",
      "left": "选交通方式",
      "right_label": "规划",
      "right": "拆任务、选工具"
    },
    {
      "left_label": "执行 / 观察",
      "left": "打车、骑车、看导航",
      "right_label": "执行 / 观察",
      "right": "调 API、读结果"
    },
    {
      "left_label": "评估 / 调整",
      "left": "到了没？要不要换路？",
      "right_label": "评估 / 调整",
      "right": "对了吗？要不要重试？",
      "accent": true
    }
  ],
  "foot": "同一个循环，换了执行主体"
}
```

<!-- IMAGE-META
seq: 4
filename: 04-prompt-vs-loop.png
method: html-card
card_type: quote
anchor: Prompt Engineering 是告诉 AI 说什么，Loop Engineering 是设计 AI 怎么做事。
-->
```card
{
  "kicker": "核心区别",
  "text": "Prompt Engineering 是告诉 AI 说什么，Loop Engineering 是设计 AI 怎么做事。",
  "src": "—— 从单轮回答，到持续完成任务"
}
```

<!-- IMAGE-META
seq: 5
filename: 05-design-checklist.png
method: html-card
card_type: checklist
anchor: 展开说，就是设计这个循环的每个环节。还是用去公园这个例子：
-->
```card
{
  "kicker": "设计清单 · LOOP ENGINEERING",
  "title": "一个好 Loop 要想清楚什么",
  "items": [
    {
      "main": "目标明确",
      "desc": "不是“处理一下”，而是说清楚交付物和完成标准"
    },
    {
      "main": "规划灵活",
      "desc": "根据任务类型选择路径，而不是固定套模板"
    },
    {
      "main": "观察持续",
      "desc": "每一步后读取结果，确认现实和预期是否一致"
    },
    {
      "main": "评估清晰",
      "desc": "能判断“完成了吗、结果对吗”，避免原地打转"
    },
    {
      "main": "调整有底线",
      "desc": "失败后换策略；超过次数或时间就退出"
    }
  ],
  "foot": "没有退出机制的循环，就是死循环"
}
```
