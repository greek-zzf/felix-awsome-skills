---
name: viral-article-structure
description: 将普通文章改写成爆款文章结构的技能。基于成功的微信和推特爆款文章分析，帮助用户重构文章使其更具吸引力、传播力和影响力。适用于技术文章、个人成长、深度思考等各类内容。
---

# 爆款文章结构改写技能

## 概述

**核心理念**：
- 先用作者个人风格改写，保证"底色"是真实的
- 再应用爆款要素优化，只是在"作者的文章"基础上增强传播力
- 而不是先套爆款模板，再试图加入个人风格（这样会很生硬）

> **执行约束和质量标准**：`workflows/execution-constraints.md`
> **8大爆款要素详解**：`patterns/viral-elements-priority-guide.md`

---

## 📁 输出配置

**文件保存路径**（如用户未指定，使用以下默认路径）：

```yaml
草稿目录: ~/mydoc/felix/draft/
最终版目录: ~/mydoc/felix/articles/
配图Prompt目录: ~/mydoc/felix/picture-prompt/

命名规则:
  - 草稿文件: {原文件名}_草稿_{日期}.md
  - 最终版文件: {原文件名}_改写_{日期}.md
  - 配图文件: {原文件名}_配图Prompts.md

日期格式: YYYYMMDD（如 20260205）
```

**执行规则**：
1. 步骤3（初稿）完成后 → 自动保存到草稿目录
2. 步骤6（最终版本）完成后 → 自动保存到最终版目录
3. 步骤7（配图Prompt）完成后 → 自动保存到配图Prompt目录
4. 如果目录不存在，提示用户是否创建
5. 如果用户在执行过程中指定了路径，使用用户指定的路径

---

## 核心工作流程（6步 + 2个可选步骤）

### 步骤1：分析原文 📖

**目标**：理解文章的类型、核心观点和目标读者

**输出**：文章类型、核心观点、目标读者、原文字数

---

### 步骤1.5：选题讨论（可选）💡

**触发条件**：创作全新内容时执行，改写现有文章时跳过

**目标**：帮助创作者判断使用方向，提供多个选题角度供选择

**输出**：3-4个选题方向 + 用户选择结果

---

### 步骤2：学习作者个人风格 🎨

**目标**：提取作者的个性和真实感

> **详细流程**：`workflows/step-2-style-learning.md`

**输出**：5-8个核心风格特征（语言风格、叙事方式、个性化表达）

---

### 步骤3：用作者风格改写初稿 ✍️

**目标**：生成一个"底色"是作者风格的初稿

> **个人素材自然融入指南**：`workflows/natural-integration-guide.md`

**输出**：用作者风格改写的初稿（还未应用爆款结构） + 自动保存到草稿目录

---

### 步骤4：三遍审校初稿 ✅

**目标**：确保初稿质量，去除 AI 腔，优化表达流畅度

> **详细审校清单**：`workflows/three-pass-review-checklist.md`

**输出**：审校后的高质量初稿

---

### 步骤5：选择爆文框架并应用结构优化 🚀

**⚠️ 执行前必须通过风格保留检查点** → `workflows/style-preservation-checkpoint.md`

**目标**：选择合适的爆文结构框架，重构文章结构，增强传播力

> **爆文框架详细说明**：`patterns/type-patterns.md`
> **平台适配指南**：`patterns/platform-patterns.md`

**输出**：选择的爆文框架 + 应用的核心要素 + 优化稿

---

### 步骤6：输出最终版本 📤

**目标**：生成改写后的最终文章

> **改写说明模板**：`templates/output-summary-template.md`

**输出**：最终版本 + 改写说明 + 自动保存到最终版目录

---

### 步骤7：生成配图 Prompt（可选）📸

**触发条件**：用户在步骤6完成后，主动要求生成配图

**目标**：为文章生成配图的 AI 绘图 prompt（封面图 2.35:1 必须）

> **详细执行流程**：`workflows/image-prompt-generation.md`

**输出**：`原文件名_配图Prompts.md` + 自动保存到配图Prompt目录

---

## 参考资源

### 模式库
1. `patterns/viral-elements-priority-guide.md` - 8大要素分级指南
2. `patterns/universal-patterns.md` - 爆款文章的普适规律
3. `patterns/type-patterns.md` - 不同类型文章的框架模板
4. `patterns/platform-patterns.md` - 不同平台的适配要求

### 工作流文档
5. `workflows/execution-constraints.md` - 执行约束和质量标准
6. `workflows/step-2-style-learning.md` - 作者风格学习流程
7. `workflows/three-pass-review-checklist.md` - 三遍审校详细清单
8. `workflows/style-preservation-checkpoint.md` - 风格保留红线检查点（步骤5执行前）
9. `workflows/natural-integration-guide.md` - 个人素材自然融入指南
10. `workflows/image-prompt-generation.md` - 配图生成完整指南

### 模板文档
9. `templates/output-summary-template.md` - 改写说明模板

### 教程文档
10. `tutorials/quick-start-guide.md` - 快速开始指南

### 参考文档
11. `references/viral-elements-explained.md` - 8大要素原理详解
12. `references/examples/review-examples.md` - 审校对比示例
13. `references/examples/style-learning-examples.md` - 风格学习示例

### 参考案例
14. `references/INDEX.md` - 案例索引（按平台和类型分类）
15. `references/wechat/deepseek-engram.md` - 微信爆款技术文章示例
16. `references/twitter/articulate-intelligently.md` - 推特爆款方法论示例

---

**版本**: v5.1
**最后更新**: 2026-02-05
**重大更新**:
- 📁 新增输出配置：自动保存草稿、最终版、配图到指定目录
- 🛡️ 新增风格保留红线检查点：防止爆款要素覆盖个人风格
- 🎨 新增个人素材自然融入指南：教AI如何自然使用个人素材库
- 🎯 Phase 5 文档结构优化：workflows 从 1729行精简到 ~950行（减少45%）
- 📁 新增 references/ 目录：承接所有详细解释和示例
- 🗑️ 删除冗余文件：patterns/universal-patterns.md（680行，与 viral-elements-priority-guide.md 重复80%）
- ✅ 文档职责分离：
  - workflows/ → 纯执行手册（检查清单、步骤流程）
  - patterns/ → 纯规则定义（要素、框架、平台）
  - references/ → 详细解释和示例（为什么、怎么做）
- 🚀 真正做到"快速可扫描的执行文档 + 按需查看的参考资料"
