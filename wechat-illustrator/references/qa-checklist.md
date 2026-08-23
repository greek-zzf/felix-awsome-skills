# 交付前 QA

## 信息价值

- [ ] 每张图都能说清“让读者一眼明白什么”。
- [ ] 删掉它会让文章变难懂；否则已删除。
- [ ] 封面 2.35:1 已规划；正文没有按字数堆图。

## 路由

- [ ] 文字 / 数字 / 结构走 `html-card`，没交给 AI。
- [ ] AI 图没有可读文字、图表、边框、页码或假 UI。
- [ ] UI / 后台 / 价格 / 数据 / 对话走真截图，没有伪造。

## 视觉系统

- [ ] 全篇只有一组 `style_mode` + `theme`。
- [ ] Editorial：同时存在纸张 / 墨洗氛围、衬线标题和 ledger / pull quote 等杂志结构。
- [ ] Editorial：大标题约 500 weight，没有粗黑 landing-page 感。
- [ ] Swiss：大标题 / 大数字 weight ≤300，没有衬线字。
- [ ] Swiss：只用一个 accent，没有渐变、圆角卡片、阴影和玻璃拟态。
- [ ] 没有无意义 SVG、blob、圆形、贴纸或假网格。

## 图片与截图

- [ ] 人脸、手、产品和关键 UI 没被裁掉或被标题压住。
- [ ] UI 截图文字可读，没有拉伸或为了填满而裁切。
- [ ] 文字压图时先使用安全区，没默认加全图黑蒙版。

## HTML 与尺寸

- [ ] 中文无 tofu，没有溢出、触边或页脚碰撞。
- [ ] compare ≤4 行，checklist / flow ≤5 条，stat ≤4 个。
- [ ] 输出像素尺寸与 `html-card-guide.md` 一致。

## 清单与文章

- [ ] 每张图有 seq / filename / method / style_mode / theme / anchor 或 position。
- [ ] `gen_images.py --dry-run` 通过。
- [ ] 插图模式中 `pic_dir` 正确，anchor 真实且唯一，没有 broken embed。
