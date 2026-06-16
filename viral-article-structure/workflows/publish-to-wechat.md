# 发布到公众号工作流

> **使用时机**：步骤 8（可选）- 文章和配图都完成后，准备复制到 md2wechat.cn 或其他排版工具发布前

---

## 🎯 解决的问题

文章里的图片引用是本地路径（`![[xx.png]]` 或 `images/xx.png`），复制到 md2wechat.cn 网页或公众号编辑器时图片显示不出来，需要手动拖图——麻烦。

**解决方案**：在复制前跑一句脚本，自动把所有图片上传到 Cloudflare R2，markdown 里的引用替换为公网 https URL。

---

## 📋 完整流程

```
文章 + 配图都已就位（步骤 7 完成）
    ↓
跑 scripts/publish-prepare.py
    ├─ 扫描 markdown 里所有图片引用
    ├─ 找到 vault 里实际文件
    ├─ 上传到 R2 bucket/{slug}/{filename}
    ├─ 用 hash 缓存去重（同文件不重复上传）
    ├─ 生成 {article}-publish.md
    └─ 自动 pbcopy 到剪贴板
    ↓
Cmd+V 粘到 md2wechat.cn
    ↓
排版完成后复制 HTML 到公众号编辑器
```

---

## ⚙️ 一次性配置（首次使用前）

### 步骤 1：在 Cloudflare 创建 R2 Bucket

1. 登录 [Cloudflare Dashboard](https://dash.cloudflare.com)
2. 左侧菜单 → **R2 Object Storage**
3. 点击 **Create Bucket**，名字建议：`felix-blog-images`（或其他易记的名字）
4. 创建后进入 bucket → **Settings**

### 步骤 2：开启 R2.dev 公网访问

1. Bucket → **Settings** → 滚到 **Public access**
2. 点击 **Allow Access** 启用 r2.dev subdomain
3. 拿到公网域名，格式类似：`https://pub-xxxxxxxxxxxxxxxxx.r2.dev`

### 步骤 3：创建 API Token

1. R2 左侧菜单 → **Manage R2 API Tokens**
2. 点 **Create API Token**
3. 配置：
   - **Permissions**：选 `Object Read & Write`
   - **Specify bucket**：选你刚创建的 bucket
   - **TTL**：建议 forever 或 1 年
4. 创建后拿到：
   - `Access Key ID`
   - `Secret Access Key`
   - `Endpoint`（包含你的 Account ID）

### 步骤 4：写到环境变量

把这段加到 `~/.zshrc`（或 `~/.bashrc`）：

```bash
# Cloudflare R2 for blog images
export R2_ACCESS_KEY_ID="your-access-key-id"
export R2_SECRET_ACCESS_KEY="your-secret-access-key"
export R2_ACCOUNT_ID="your-cloudflare-account-id"
export R2_BUCKET="felix-blog-images"
export R2_PUBLIC_URL_BASE="https://pub-xxxxxxxxxxxxxxxxx.r2.dev"
```

然后 `source ~/.zshrc` 生效。

### 步骤 5：装依赖

```bash
pip install boto3
```

R2 用的是 S3 兼容协议，所以用 boto3（AWS S3 SDK）即可。

---

## 🚀 日常使用

### 标准用法

```bash
python3 ~/.claude/skills/viral-article-structure/scripts/publish-prepare.py \
  --article "/Users/zhouzhaofeng/mydoc/felix/articles/AI 不只是写代码了——我用 Codex 做完了一个 iOS App.md" \
  --slug "Codex做iOS App"
```

**执行结果**：
- 在 R2 上传到 `felix-blog-images/Codex做iOS App/01-cover.png` 等
- 生成 `articles/AI 不只是写代码了...-publish.md`
- 自动复制发布版 markdown 到剪贴板
- 直接 Cmd+V 粘到 md2wechat.cn

### 参数说明

| 参数 | 必须 | 说明 |
|------|------|------|
| `--article` | ✅ | 文章 markdown 路径 |
| `--slug` | ✅ | R2 上的子目录名（按文章主题，便于管理）|
| `--vault-root` | | vault 根目录，默认从文章路径自动推断（找 `.obsidian` 目录）|
| `--no-copy` | | 不要 pbcopy 到剪贴板 |
| `--dry-run` | | 只扫描、不上传、不写文件，用于验证 |

### 推荐：dry-run 先验证一遍

```bash
python3 publish-prepare.py --article xx.md --slug "xx" --dry-run
```

会列出：
- 发现多少个图片引用
- 每个文件能不能在本地找到
- 上传后会得到什么 URL

---

## 🛡 设计细节

### 1. 去重缓存

脚本在 vault 根目录维护 `.r2-uploaded.json`，格式：

```json
{
  "abc123def456789a": "https://pub-xxx.r2.dev/Codex做iOS App/01-cover.png",
  "..."
}
```

key 是文件 sha256 前 16 位。同一个文件**不会重复上传**。

如果你想强制重新上传某张图，删除 `.r2-uploaded.json` 里对应的条目即可。

### 2. 支持两种 markdown 图片语法

```markdown
![[xx.png]]              ← Obsidian 双链
![[xx.png|alt text]]     ← Obsidian 双链 + alt
![alt](images/xx.png)    ← 标准 markdown
```

输出统一为标准语法：`![alt](https://...)`，兼容所有 markdown 渲染器。

### 3. 失败兜底

某张图上传失败：
- 不阻塞其他图
- 保留原本地引用（不替换）
- 报告结尾列出失败列表
- 退出码 1（脚本可被脚本检测）

### 4. ContentType 正确

上传时设置正确的 `Content-Type`（image/png、image/jpeg 等），确保浏览器能正确渲染。同时设置 `Cache-Control: public, max-age=31536000`（一年），CDN 永久缓存。

---

## ❓ 常见问题

### Q：r2.dev 域名长得很丑，能换成自定义域名吗？

A：可以。在 R2 bucket → Settings → Custom Domains，绑你自己的域名（需要在 Cloudflare DNS 管理）。然后改环境变量 `R2_PUBLIC_URL_BASE` 为新域名即可。

### Q：上传到 R2 的图片，公网谁都能访问吗？

A：是的。R2 public access 开启后，bucket 里所有 object 都能被 URL 直接访问。但因为 URL 含 `{slug}/{filename}`，没人知道你的 slug 也访问不到（属于 security through obscurity）。如果有敏感内容，不要传 R2。

### Q：R2 免费额度是多少？

A：10GB 存储 + 100 万次 Class A 操作（写）+ 1000 万次 Class B 操作（读）/月，**免费**。对于个人博客图片，几年都用不完。

### Q：脚本会修改原文章吗？

A：**不会**。原文章保持本地引用不变（你在 Obsidian 里浏览仍然能看图），脚本生成的是一个**新的** `{article}-publish.md` 文件。

### Q：每篇文章用不同的 slug，R2 上会越堆越多吗？

A：会，但 R2 免费 10GB 够堆很多年。如果想清理，登录 Cloudflare Dashboard → R2 → bucket → 按目录删除即可。

---

## 🔗 与其他 skill 步骤的关系

```
步骤 1-6：改写文章（核心爆款流程）
    ↓
步骤 7：生成配图（Codex CLI 自动生图 + 插入文章）
    ↓
步骤 8：发布准备（本工作流）   ← 你在这里
    ├─ 上传图片到 R2
    ├─ 生成 -publish.md
    └─ pbcopy 到剪贴板
    ↓
人工操作：md2wechat.cn 排版 → 公众号编辑器
```

---

**版本**: v1.0
**最后更新**: 2026-05-27
**依赖**: boto3、Cloudflare R2 凭证
**适用于**: viral-article-structure skill 步骤 8
