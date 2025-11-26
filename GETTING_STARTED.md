# GlitterAI - Getting Started Guide

## 快速启动

### 方法一：使用启动脚本（推荐）

1. **启动后端服务器**（在一个终端窗口）：
   ```bash
   cd /Users/brycewang/glitterai
   ./start-backend.sh
   ```

   后端服务将在 http://localhost:8000 运行
   API文档可访问: http://localhost:8000/docs

2. **启动前端应用**（在另一个终端窗口）：
   ```bash
   cd /Users/brycewang/glitterai
   ./start-frontend.sh
   ```

   前端应用将在 http://localhost:3000 运行

### 方法二：手动启动

#### 后端

```bash
cd /Users/brycewang/glitterai/backend

# 激活虚拟环境
source venv/bin/activate

# 启动服务器
uvicorn app.main:app --reload --port 8000
```

#### 前端

```bash
cd /Users/brycewang/glitterai/frontend

# 启动开发服务器
npm run dev
```

## 主要功能展示

### 1. 首页
- 访问 http://localhost:3000
- 展示优雅的封面照片 "Elegance is never out of time"
- 精选产品集合
- 畅销产品展示

### 2. 产品列表页
- 访问 http://localhost:3000/products
- 浏览所有珠宝产品
- 按分类筛选（耳环、戒指、手链、项链）

### 3. 产品详情页
- 点击任何产品查看详情
- 多图展示
- 材质说明
- 库存信息
- 添加到购物车功能

### 4. API文档
- 访问 http://localhost:8000/docs
- 完整的RESTful API文档
- 可直接在浏览器中测试API

## 产品目录

当前数据库包含6款精选珠宝产品：

1. **紫宝石珍珠耳钉** - $299
   - 材质：纯银、天然珍珠、紫宝石
   - 4张产品图片

2. **蓝宝石星辰戒指套装** - $899
   - 材质：18K镀金纯银、蓝宝石、钻石
   - 3张产品图片

3. **紫水晶蝴蝶结吊坠耳环** - $449
   - 材质：纯银、紫水晶、珍珠、钻石
   - 3张产品图片

4. **红宝石花朵戒指** - $1,899
   - 材质：18K白金、红宝石、粉色蓝宝石、钻石
   - 2张产品图片

5. **珍珠钻石手链** - $1,299
   - 材质：18K金、天然珍珠、钻石
   - 2张产品图片

6. **复古钻石镂空戒指** - $699
   - 材质：纯银、钻石
   - 1张产品图片

## 技术架构

### 后端
- **FastAPI**: 现代、高性能的Python Web框架
- **SQLAlchemy**: 强大的ORM
- **SQLite**: 轻量级数据库（生产环境可升级到PostgreSQL/MySQL）
- **Pydantic**: 数据验证和设置管理
- **Uvicorn**: ASGI服务器

### 前端
- **Next.js 15**: React框架，使用App Router
- **TypeScript**: 类型安全的JavaScript
- **Tailwind CSS**: 实用优先的CSS框架
- **Axios**: HTTP客户端

## 设计特点

✨ **奢华极简主义美学**
- 灵感来源于Safira.com
- 干净优雅的布局
- 充足的留白空间
- 精致的产品展示

📱 **响应式设计**
- 完美支持移动端、平板和桌面设备
- 触控优化的交互

⚡ **高性能**
- Next.js服务端渲染
- 图片懒加载
- 优化的API查询

🎨 **专业级UI**
- Playfair Display衬线字体用于标题
- Inter无衬线字体用于正文
- 优雅的悬停效果
- 流畅的过渡动画

## 下一步开发建议

可以添加的功能：

1. **购物车**
   - 本地存储
   - 数量管理
   - 价格计算

2. **用户认证**
   - 注册/登录
   - 个人资料管理
   - 订单历史

3. **结账流程**
   - 地址管理
   - 支付集成（Stripe/PayPal）
   - 订单确认

4. **后台管理**
   - 产品管理
   - 订单管理
   - 库存管理

5. **高级功能**
   - 搜索功能
   - 产品评价
   - 愿望清单
   - 邮件通知

## 项目结构

```
glitterai/
├── backend/              # FastAPI后端
│   ├── app/
│   │   ├── api/         # API端点
│   │   ├── core/        # 核心配置
│   │   ├── models/      # 数据模型
│   │   ├── schemas/     # Pydantic模式
│   │   └── services/    # 业务逻辑
│   ├── init_db.py       # 数据库初始化
│   └── glitterai.db     # SQLite数据库
├── frontend/            # Next.js前端
│   ├── app/            # 页面（App Router）
│   ├── components/     # React组件
│   ├── lib/            # API客户端
│   └── types/          # TypeScript类型
├── doc/                # 产品图片
├── README.md           # 项目文档
└── GETTING_STARTED.md  # 本文档

```

## 故障排除

### 后端无法启动
- 确保Python 3.10+已安装
- 检查虚拟环境是否正确激活
- 查看requirements.txt中的依赖是否都已安装

### 前端无法启动
- 确保Node.js 18+已安装
- 删除node_modules并重新运行npm install
- 检查3000端口是否被占用

### 图片无法显示
- 确保doc目录包含所有产品图片
- 检查后端是否正确挂载了静态文件目录
- 验证图片路径是否正确

### API连接失败
- 确保后端服务器在8000端口运行
- 检查CORS设置
- 验证.env.local中的API_URL配置

## 性能优化建议

生产环境部署时：

1. **后端**
   - 使用PostgreSQL替代SQLite
   - 添加Redis缓存
   - 使用gunicorn多进程部署
   - 配置CDN处理静态文件

2. **前端**
   - 运行npm run build
   - 使用Vercel/Netlify部署
   - 启用图片优化
   - 配置CDN

## 联系方式

如有问题或需要技术支持，请查看项目文档或联系开发团队。

---

**祝您展示顺利！** 🚀
