# ⚡ Vercel 部署 - 快速指南

## 🚀 最简单方法（3 步）

### 1️⃣ 访问 Vercel

打开 [vercel.com/new](https://vercel.com/new)

### 2️⃣ 导入仓库

- 选择：`brycewang-stanford/glitterai`
- 点击 **Import**

### 3️⃣ 配置并部署

```
Framework Preset:  Next.js
Root Directory:    frontend       ← 重要！
环境变量:           留空          ← 不要设置任何变量！
```

点击 **Deploy** → 完成！🎉

---

## 📋 详细配置

在 Vercel 项目配置页面：

| 设置项 | 值 |
|--------|---|
| Framework | `Next.js` (自动检测) |
| Root Directory | `frontend` |
| Build Command | `npm run build` (默认) |
| Output Directory | `.next` (默认) |
| Install Command | `npm install` (默认) |

### ⚠️ 环境变量

**留空！不要设置任何环境变量！**

❌ 不要设置：
- `NEXT_PUBLIC_API_URL`
- `NEXTAUTH_URL`
- `GITHUB_CLIENT_ID`

✅ 自动使用静态数据

---

## 🔍 验证部署

部署完成后，访问您的网站：

### 检查清单

1. ✅ 打开网站 URL
2. ✅ 查看主页（应该正常显示）
3. ✅ 点击 "Shop Collection"
4. ✅ 应该看到 6 个产品
5. ✅ 打开浏览器控制台（F12）
6. ✅ 应该看到：`[API] Using STATIC data source`

如果看到 Network Error → 检查是否误设置了环境变量

---

## 🛠️ 使用 CLI 部署

```bash
# 安装 Vercel CLI
npm i -g vercel

# 使用脚本部署
./deploy-vercel.sh

# 或手动部署
cd frontend
vercel            # 预览部署
vercel --prod     # 生产部署
```

---

## 🔄 更新内容

修改产品数据后自动重新部署：

```bash
# 1. 编辑产品
vim frontend/data/products.json

# 2. 提交
git add -A
git commit -m "Update products"
git push

# 3. Vercel 自动部署！
```

---

## 📱 访问链接

部署后会得到：
- 预览链接：`https://glitterai-xxx.vercel.app`
- 生产链接：`https://glitterai.vercel.app`

---

## 💡 常见问题

**Q: 看到 Network Error？**
A: 删除所有环境变量

**Q: 如何添加产品？**
A: 编辑 `frontend/data/products.json`

**Q: 能用自定义域名吗？**
A: 可以！Vercel → Settings → Domains

**Q: 要钱吗？**
A: 免费！（Vercel Hobby 计划）

---

## 📚 完整文档

详细说明请查看：
- [VERCEL_DEPLOY.md](VERCEL_DEPLOY.md) - 完整部署指南
- [README_VERCEL.md](README_VERCEL.md) - 静态版本说明

---

**部署愉快！** 🚀
