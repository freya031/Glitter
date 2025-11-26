# GlitterAI Admin System

> **Enterprise-grade content management for your luxury jewelry e-commerce platform**

![Admin System](https://img.shields.io/badge/Admin-Ready-success)
![Security](https://img.shields.io/badge/Security-OWASP%20Compliant-blue)
![Auth](https://img.shields.io/badge/Auth-GitHub%20OAuth-black)

## 🎯 Why This Admin System?

Built for **non-technical users** who need to manage a professional e-commerce site without coding knowledge.

### Key Benefits

✅ **No Technical Skills Required** - Intuitive drag-and-drop interface
✅ **Secure** - GitHub OAuth, no passwords to remember
✅ **Professional** - Industry-standard security practices
✅ **Fast** - Optimized image processing and uploads
✅ **Flexible** - Role-based permissions for team management
✅ **Auditable** - Complete action logging for compliance

## 🚀 What Can You Do?

### Product Management
- **Upload Products** with multiple high-resolution images
- **Edit Anytime** - Update prices, descriptions, stock
- **Drag & Drop Images** - No complicated upload forms
- **Auto-Optimization** - Images are automatically resized and compressed
- **SEO-Friendly** - Auto-generate clean URLs
- **Organize** - Categories, featured items, bestsellers

### User Management
- **GitHub Login** - One-click secure authentication
- **Team Roles** - Admin, Editor, Viewer permissions
- **Audit Trail** - See who changed what and when
- **Secure** - Enterprise-grade security standards

### Media Management
- **Multi-Upload** - Add multiple product images at once
- **Image Gallery** - Manage product photo galleries
- **Automatic Compression** - Save bandwidth, faster loading
- **Safe Uploads** - Virus scanning and validation

## 📸 Screenshots

### Admin Dashboard
![Dashboard Preview](docs/screenshots/dashboard.png)
*Clean, intuitive dashboard with key metrics*

### Product Management
![Product Management](docs/screenshots/products.png)
*Manage all products in one place*

### Create New Product
![Create Product](docs/screenshots/create-product.png)
*Simple form with drag-and-drop image upload*

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│         Frontend (Next.js + NextAuth)       │
│  - Admin Dashboard                          │
│  - Product Management UI                    │
│  - Image Upload Interface                   │
└────────────────┬────────────────────────────┘
                 │ HTTPS/JWT
┌────────────────▼────────────────────────────┐
│         Backend API (FastAPI)               │
│  - GitHub OAuth Integration                 │
│  - Role-Based Access Control                │
│  - Image Processing & Storage               │
│  - Audit Logging                            │
└────────────────┬────────────────────────────┘
                 │
┌────────────────▼────────────────────────────┐
│         Database (SQLite/PostgreSQL)        │
│  - Products                                 │
│  - Categories                               │
│  - Admin Users                              │
│  - Audit Logs                               │
└─────────────────────────────────────────────┘
```

## 🔒 Security Features

### Authentication
- ✅ GitHub OAuth 2.0 (no password storage)
- ✅ JWT token-based API authentication
- ✅ Automatic token expiration
- ✅ Secure session management

### Authorization
- ✅ Role-Based Access Control (RBAC)
- ✅ Permission checks on every action
- ✅ First user auto-promoted to Admin

### Data Protection
- ✅ SQL Injection prevention (parameterized queries)
- ✅ XSS protection (input sanitization)
- ✅ CSRF token validation
- ✅ File upload validation
- ✅ Rate limiting

### Compliance
- ✅ OWASP Top 10 compliant
- ✅ Complete audit logging
- ✅ IP address tracking
- ✅ User agent logging

## ⚡ Quick Start

### Prerequisites
- Python 3.8+
- Node.js 18+
- GitHub account

### 5-Minute Setup

```bash
# 1. Clone and navigate to project
cd glitterai

# 2. Set up GitHub OAuth (see QUICK_START_ADMIN.md)

# 3. Backend setup
cd backend
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your GitHub OAuth credentials
python migrate_admin.py
uvicorn app.main:app --reload

# 4. Frontend setup (new terminal)
cd frontend
npm install
cp .env.example .env.local
# Edit .env.local with same credentials
npm run dev

# 5. Login at http://localhost:3000/admin/login
```

**Detailed guide:** [QUICK_START_ADMIN.md](QUICK_START_ADMIN.md)

## 📚 Documentation

- **[Quick Start Guide](QUICK_START_ADMIN.md)** - Get started in 5 minutes
- **[Complete Admin Guide](ADMIN_SYSTEM_GUIDE.md)** - Full documentation
- **[API Reference](http://localhost:8000/docs)** - Interactive API docs

## 🎓 How to Use

### Adding Your First Product

1. **Login**: Visit `/admin/login` and sign in with GitHub
2. **Navigate**: Go to Dashboard → "Add New Product"
3. **Fill Form**:
   - Name: "Diamond Ring"
   - Price: $999
   - Stock: 10
   - Category: Rings
4. **Upload Images**: Drag & drop product photos
5. **Save**: Click "Create Product"

**That's it!** Your product is now live on the website.

### Managing Existing Products

1. Go to **Manage Products**
2. Search or browse products
3. Click **Edit** to modify
4. Click **Delete** to remove

### Team Management

Assign roles to team members:
- **Admin** - Full access, can manage users
- **Editor** - Can add/edit/delete products
- **Viewer** - Read-only access

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern, fast Python API framework
- **SQLAlchemy** - Powerful ORM
- **Pydantic** - Data validation
- **Pillow** - Image processing
- **Python-JOSE** - JWT tokens
- **Httpx** - Async HTTP client

### Frontend
- **Next.js 15** - React framework with App Router
- **NextAuth.js** - Authentication
- **TypeScript** - Type safety
- **TailwindCSS** - Modern styling
- **React Hook Form** - Form management
- **React Dropzone** - File uploads

### Database
- **SQLite** (development)
- **PostgreSQL** (production recommended)

## 🌟 Features in Detail

### Product Management
- [x] Create products with multiple images
- [x] Edit all product details
- [x] Delete products (with confirmation)
- [x] Bulk image upload
- [x] Auto-generate SEO slugs
- [x] Stock management
- [x] Featured products
- [x] Bestseller badges
- [x] Category organization

### Image Handling
- [x] Drag-and-drop upload
- [x] Multiple file support
- [x] Image preview before upload
- [x] Automatic optimization (resize + compress)
- [x] Format validation (JPEG, PNG, WebP)
- [x] Size validation (max 10MB)
- [x] Content verification (prevent malicious files)

### User Experience
- [x] Responsive design (mobile, tablet, desktop)
- [x] Real-time search
- [x] Loading indicators
- [x] Error messages
- [x] Success notifications
- [x] Form validation
- [x] Auto-save drafts (coming soon)

## 🔐 Security Best Practices

### For Production

1. **Use HTTPS only**
2. **Set strong secret keys** (32+ characters random)
3. **Use PostgreSQL** instead of SQLite
4. **Enable CORS** only for your domain
5. **Keep dependencies updated**
6. **Monitor audit logs** regularly
7. **Backup database** daily
8. **Use environment variables** (never commit secrets)

See [ADMIN_SYSTEM_GUIDE.md](ADMIN_SYSTEM_GUIDE.md) for details.

## 📊 API Endpoints

### Authentication
```
POST /api/v1/auth/github/callback - Exchange OAuth code for JWT
GET  /api/v1/auth/me               - Get current user
GET  /api/v1/auth/github/login-url - Get GitHub login URL
```

### Products (Admin)
```
GET    /api/v1/admin/products     - List all products
POST   /api/v1/admin/products     - Create product (multipart/form-data)
PUT    /api/v1/admin/products/:id - Update product
DELETE /api/v1/admin/products/:id - Delete product
```

### Upload
```
POST /api/v1/admin/upload - Upload single image
```

**Full API docs:** http://localhost:8000/docs

## 🧪 Testing

```bash
# Backend tests (coming soon)
cd backend
pytest

# Frontend tests (coming soon)
cd frontend
npm test
```

## 🚢 Deployment

### Recommended Stack
- **Vercel** - Frontend hosting
- **Railway/Render** - Backend hosting
- **Supabase/Neon** - PostgreSQL database
- **Cloudflare R2** - Image storage (optional)

### Environment Variables

Ensure these are set in production:
```env
# Backend
DATABASE_URL=postgresql://...
SECRET_KEY=<random-32-chars>
GITHUB_CLIENT_ID=...
GITHUB_CLIENT_SECRET=...
CORS_ORIGINS=https://yourdomain.com

# Frontend
NEXT_PUBLIC_API_URL=https://api.yourdomain.com
NEXTAUTH_URL=https://yourdomain.com
NEXTAUTH_SECRET=<random-32-chars>
GITHUB_CLIENT_ID=...
GITHUB_CLIENT_SECRET=...
```

## 🤝 Contributing

This is a proprietary project. For issues or feature requests, please contact the development team.

## 📝 License

All rights reserved. This software is proprietary and confidential.

## 🆘 Support

### Documentation
- [Quick Start Guide](QUICK_START_ADMIN.md)
- [Complete Guide](ADMIN_SYSTEM_GUIDE.md)
- [API Reference](http://localhost:8000/docs)

### Troubleshooting
Common issues and solutions are in [ADMIN_SYSTEM_GUIDE.md](ADMIN_SYSTEM_GUIDE.md#troubleshooting)

### Contact
For urgent issues, contact the development team.

---

## 🎉 What Makes This Special?

### Built for Non-Technical Users
- No coding required
- Intuitive interface
- Clear instructions
- Helpful error messages

### Enterprise-Grade Security
- OWASP Top 10 compliant
- Industry-standard authentication
- Complete audit trails
- Regular security updates

### Production-Ready
- Scalable architecture
- Optimized performance
- Comprehensive logging
- Easy deployment

### Modern Tech Stack
- Latest frameworks
- Best practices
- Clean code
- Well documented

---

**Ready to manage your store?** Start with [QUICK_START_ADMIN.md](QUICK_START_ADMIN.md)

**Questions?** Read [ADMIN_SYSTEM_GUIDE.md](ADMIN_SYSTEM_GUIDE.md)

**API Docs:** http://localhost:8000/docs
