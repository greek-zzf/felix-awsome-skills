# 配图 AI 绘图 Prompt 生成指南

> **使用时机**：步骤7（可选） - 用户在文章改写完成后，主动要求生成配图 prompt

---

## 📋 配图生成流程

```
文章改写完成（步骤6）
    ↓
用户请求生成配图
    ↓
【1】生成封面图 Prompt（必须，2.35:1）
    ↓
【2】识别内容图位置
    ↓
【3】生成内容图 Prompts
    ↓
【4】输出配图 Prompt 清单文件
```

---

## 1. 生成封面图 Prompt（必须）

### 封面图要求

- **比例**：2.35:1（横版封面）⭐ 强制要求
- **风格**：根据文章类型和目标平台调整
- **内容**：提炼文章核心视觉元素，避免文字

### Prompt 结构模板

```
[风格描述], [主体物], [场景/背景], [情绪/氛围], [色调],
aspect ratio 2.35:1, high quality, [技术参数]
```

### 各类型封面图风格指南

#### 技术类文章封面

**风格关键词**：Modern tech illustration, Digital art, Cyberpunk style, Isometric design

**色调**：蓝色系（科技感）、紫色系（创新感）、渐变色

**示例**：
```
文章：DeepSeek Engram 大模型缓存机制

Prompt:
Modern tech illustration, a glowing neural network brain with floating
dictionary books around it, digital cyberpunk background with data
streams, blue and purple gradient lighting, futuristic atmosphere,
concept art style, aspect ratio 2.35:1, high quality, 8k, clean
composition
```

#### 成长类文章封面

**风格关键词**：Inspirational illustration, Warm color palette, Abstract concept art

**色调**：暖色系（温暖、希望）、金色/橙色（成长、突破）

**示例**：
```
文章：如何在一天内改变人生

Prompt:
Inspirational abstract illustration, a person climbing from darkness
to light, golden sunrise background, warm orange and yellow gradient,
hopeful and empowering atmosphere, minimalist design, aspect ratio
2.35:1, high quality, clean and modern
```

#### 方法论类文章封面

**风格关键词**：Educational illustration, Diagram style, Clean and organized

**色调**：中性色系（专业感）、多色组合（结构感）

---

## 2. 识别内容图位置

### 自动识别规则

#### 必须配图的位置（优先级：高）

1. **重要概念解释**：技术架构图、流程图、系统示意图
   - 标注格式：`[图片：[概念名称]示意图]`

2. **类比场景的可视化**：将抽象概念转化为具体画面
   - 标注格式：`[图片：[类比场景]示意图]`

3. **数据对比或图表**：性能对比、效果展示、实验结果
   - 标注格式：`[图片：[数据类型]对比图表]`

#### 推荐配图的位置（优先级：中）

1. **情感共鸣点配图**：个人故事场景、情绪表达画面
2. **长段落后的节奏调整**：每800-1000字配1张图

### 配图数量建议

| 文章长度 | 推荐配图数量（含封面） |
|---------|---------------------|
| 短文（≤1000字） | 2-4张 |
| 中文（1000-3000字） | 4-7张 |
| 长文（≥3000字） | 7-10张 |

---

## 3. 生成内容图 Prompts

### Prompt 生成原则

1. **准确性**：Prompt 要准确描述画面内容
2. **简洁性**：避免冗长，抓住核心视觉元素
3. **一致性**：整篇文章的配图风格保持一致
4. **可执行性**：AI 绘图工具能够理解和生成

### 不同类型配图的 Prompt 模板

#### 类型1：概念图解

**模板**：
```
[风格], [核心概念的视觉化表达], [辅助元素],
[配色方案], diagram style, clear and simple, high quality
```

**示例**：
```
Prompt:
Modern tech diagram, neural network with highlighted memory module,
data flow arrows showing caching process, blue and white color
scheme, clean diagram style, isometric view, high quality, easy
to understand

中文说明：
现代科技示意图，突出显示记忆模块的神经网络，带有缓存流程的
数据流箭头，蓝白配色，清晰的图表风格，等距视图
```

#### 类型2：场景配图

**模板**：
```
[场景描述], [主要元素], [氛围/情绪], [艺术风格],
warm/cool lighting, aspect ratio 16:9 or 1:1, high quality
```

#### 类型3：数据可视化

**模板**：
```
Clean data visualization, [图表类型], [数据对比内容],
professional style, [配色], clear labels, high quality
```

#### 类型4：情感/氛围配图

**模板**：
```
[情感关键词] illustration, [主体], [环境/背景],
[色调], [艺术风格], emotional, high quality
```

---

## 4. 输出配图 Prompt 清单

### 清单文件格式

**文件名**：`原文件名_配图Prompts.md`

**完整模板**：

```markdown
# 配图 AI 绘图 Prompt 清单

## 文章信息
- 标题：[文章标题]
- 类型：技术类 / 成长类 / 思考类 / 方法论类
- 目标平台：微信 / 推特 / 知乎 / 小红书
- 推荐配图数量：[X]张（含封面）

---

## 封面图（必须，比例 2.35:1）

### Prompt:
```
[完整的英文 prompt，必须包含 aspect ratio 2.35:1]
```

### 中文说明:
[用中文解释这张图的视觉元素、风格、色调]

### 推荐工具:
- Midjourney
- DALL-E 3
- Stable Diffusion

---

## 内容配图

### 图1：[标题或位置描述]

**出现位置**：第[X]段后 / [小标题]部分

**类型**：概念图解 / 场景配图 / 数据图表 / 情感配图

**优先级**：高 / 中 / 低

**Prompt**:
```
[完整的英文 prompt]
```

**中文说明**:
[用中文解释这张图的视觉元素]

---

[继续添加更多配图...]

---

## 使用建议

### 生成顺序
1. 先生成封面图（最重要）
2. 再生成高优先级的内容图
3. 最后生成中低优先级的配图

### 风格一致性检查
- [ ] 所有配图风格是否统一？
- [ ] 色调是否协调？
- [ ] 是否符合文章类型和平台特性？
```

---

## 💡 Prompt 编写技巧

### 结构化编写

**好的 Prompt 结构**：
```
主体 + 环境 + 风格 + 氛围 + 技术参数
```

**示例**：
```
✅ 好的 Prompt:
Modern neural network visualization, glowing nodes and connections,
dark tech background, blue and purple lighting, digital art style,
high quality, 8k

❌ 模糊的 Prompt:
A picture about AI and brain
```

### 关键词优化

| 目标 | 推荐关键词 |
|------|----------|
| 提升质量 | high quality, 8k, detailed, professional |
| 控制风格 | illustration, photography, 3D render, watercolor |
| 调整氛围 | warm, cold, mysterious, hopeful, dramatic |
| 优化构图 | centered, wide angle, close-up, isometric view |

---

## 📊 平台特定建议

### 微信公众号

**封面图**：比例 2.35:1（强制），风格专业、有深度，蓝色系/深色系显得专业

**内容图**：多用图表、示意图，避免纯装饰性配图

### 推特 / X

**封面图**：比例 2.35:1，简洁、有冲击力，高对比度

**内容图**：减少配图数量，只在关键洞察处配图

### 小红书

**封面图**：比例 2.35:1 或 3:4（竖版），明亮、活泼，暖色系、高饱和度

**内容图**：多配图（小红书重视觉），风格统一且有个性

---

## ✅ 质量检查清单

### 封面图检查
- [ ] 比例是否为 2.35:1？⭐ 强制要求
- [ ] 视觉元素是否清晰？
- [ ] 风格是否符合文章类型？
- [ ] 是否避免了文字？

### 内容图检查
- [ ] 数量是否合适？
- [ ] 位置是否合理？
- [ ] 风格是否统一？
- [ ] Prompt 是否清晰可执行？

### 整体检查
- [ ] 所有 Prompt 都是英文？
- [ ] 风格是否协调一致？
- [ ] 是否标注了优先级？

---

**版本**: v2.0
**最后更新**: 2026-01-27
**适用于**: viral-article-structure skill 步骤7
