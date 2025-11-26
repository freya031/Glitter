# 🚀 Vercel 纯静态部署指南

## 快速部署（3 分钟）

### 方法 1: 通过 Vercel 网站部署（推荐）

1. **登录 Vercel**
   - 访问 [vercel.com](https://vercel.com)
   - 使用 GitHub 账号登录

2. **导入项目**
   - 点击 **"Add New..."** → **"Project"**
   - 选择您的 GitHub 仓库：`glitterai`
   - 点击 **"Import"**

3. **配置项目**
   ```
   Framework Preset: Next.js
   Root Directory: frontend
   Build Command: npm run build
   Output Directory: .next
   Install Command: npm install
   ```

4. **环境变量设置**

   **重要：不要设置任何环境变量！**

   留空即可，这样会自动使用静态数据。

5. **部署**
   - 点击 **"Deploy"**
   - 等待 1-2 分钟
   - 完成！🎉

---

### 方法 2: 使用 Vercel CLI

```bash
# 1. 安装 Vercel CLI
npm i -g vercel

# 2. 登录
vercel login

# 3. 进入前端目录
cd frontend

# 4. 部署
vercel

# 按照提示操作：
# - Set up and deploy? Yes
# - Which scope? 选择您的账号
# - Link to existing project? No
# - What's your project's name? glitterai
# - In which directory is your code located? ./
# - Want to override the settings? No

# 5. 生产部署
vercel --prod
```

---

### 方法 3: 一键部署按钮

点击下面的按钮一键部署：

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/brycewang-stanford/glitterai&project-name=glitterai&root-directory=frontend)

---

## ✅ 验证部署

部署完成后，访问您的网站 URL（例如 `https://glitterai.vercel.app`）

检查：
1. ✅ 主页加载正常
2. ✅ 产品列表显示 6 个商品
3. ✅ 分类页面正常
4. ✅ 产品详情页正常
5. ✅ 浏览器控制台显示：`[API] Using STATIC data source`

---

## 🔧 重要配置说明

### 为什么不需要设置环境变量？

代码会自动检测：
```javascript
const USE_STATIC_DATA = !process.env.NEXT_PUBLIC_API_URL ||
                        process.env.NEXT_PUBLIC_API_URL === '';
```

- ❌ **不设置** `NEXT_PUBLIC_API_URL` → 使用静态 JSON 数据 ✅
- ✅ **设置** `NEXT_PUBLIC_API_URL` → 使用后端 API

### 静态数据来源

```
frontend/
├── data/
│   ├── products.json     # 6 个珠宝产品
│   └── categories.json   # 4 个分类
```

---

## 📝 自定义域名（可选）

1. 在 Vercel 项目设置中
2. 进入 **Domains**
3. 添加您的域名
4. 按照提示配置 DNS

---

## 🔄 自动部署

配置完成后，每次推送到 GitHub main 分支，Vercel 会自动重新部署！

```bash
# 修改产品数据
vim frontend/data/products.json

# 提交并推送
git add -A
git commit -m "Update products"
git push origin main

# Vercel 自动部署！
```

---

## 📊 性能优化

Vercel 自动提供：
- ✅ 全球 CDN 分发
- ✅ 自动 HTTPS
- ✅ 图片优化
- ✅ 边缘缓存
- ✅ 零配置

---

## ❓ 常见问题

### Q: 部署后看到 Network Error？
**A:** 确保没有设置 `NEXT_PUBLIC_API_URL` 环境变量

### Q: 如何添加新产品？
**A:** 编辑 `frontend/data/products.json`，提交推送即可

### Q: 能否连接后端？
**A:** 可以！在 Vercel 环境变量中设置：
```
NEXT_PUBLIC_API_URL=https://your-backend-api.com/api/v1
```

### Q: 如何查看部署日志？
**A:** Vercel 项目 → Deployments → 点击具体部署 → Function Logs

### Q: 支持自定义域名吗？
**A:** 支持！在项目设置 → Domains 中添加

---

## 🎯 下一步

部署成功后，您可以：

1. **添加 Google Analytics**
   ```env
   NEXT_PUBLIC_GOOGLE_ANALYTICS_ID=G-XXXXXXXXXX
   ```

2. **优化 SEO**
   - 在 `frontend/app/layout.tsx` 中配置 metadata

3. **添加更多产品**
   - 编辑 `frontend/data/products.json`

4. **升级到完整版**
   - 部署后端 API
   - 设置 `NEXT_PUBLIC_API_URL`
   - 启用管理系统

---

## 🆘 需要帮助？

- Vercel 文档: https://vercel.com/docs
- Next.js 文档: https://nextjs.org/docs
- 项目 Issues: https://github.com/brycewang-stanford/glitterai/issues

---

**祝您部署顺利！** 🎉
