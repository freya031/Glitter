# Quick Start Guide - Admin System

## 5-Minute Setup

### Step 1: Create GitHub OAuth App (2 minutes)

1. Visit https://github.com/settings/developers
2. Click **"New OAuth App"**
3. Fill in:
   - Application name: `GlitterAI Admin`
   - Homepage URL: `http://localhost:3000`
   - Callback URL: `http://localhost:3000/api/auth/callback/github`
4. Click **"Register application"**
5. Copy **Client ID** and generate **Client Secret**

### Step 2: Configure Backend (1 minute)

```bash
cd backend

# Copy and edit .env file
cp .env.example .env

# Update these lines with your GitHub OAuth credentials:
# GITHUB_CLIENT_ID=paste_your_client_id_here
# GITHUB_CLIENT_SECRET=paste_your_client_secret_here

# Generate a random SECRET_KEY (run this command):
python -c "import secrets; print('SECRET_KEY=' + secrets.token_urlsafe(32))"
# Copy the output and replace SECRET_KEY in .env
```

### Step 3: Configure Frontend (1 minute)

```bash
cd frontend

# Copy and edit environment file
cp .env.example .env.local

# Update with same GitHub credentials:
# GITHUB_CLIENT_ID=same_as_backend
# GITHUB_CLIENT_SECRET=same_as_backend

# Generate NEXTAUTH_SECRET:
openssl rand -base64 32
# Copy output and set as NEXTAUTH_SECRET in .env.local
```

### Step 4: Install & Run (1 minute)

**Backend:**
```bash
cd backend
pip install -r requirements.txt
python migrate_admin.py  # Create admin tables
uvicorn app.main:app --reload --port 8000
```

**Frontend (new terminal):**
```bash
cd frontend
npm install
npm run dev
```

### Step 5: Login

1. Open http://localhost:3000/admin/login
2. Click "Sign in with GitHub"
3. Authorize the app
4. You're now the admin! 🎉

## What You Can Do Now

- ✅ **Add Products**: http://localhost:3000/admin/products/new
- ✅ **Manage Products**: http://localhost:3000/admin/products
- ✅ **View Dashboard**: http://localhost:3000/admin/dashboard
- ✅ **View Store**: http://localhost:3000

## Key Features

### 1. Create Products
- Upload multiple images (drag & drop)
- Auto-generate SEO-friendly URLs
- Set pricing, stock, categories
- Mark as featured/bestseller

### 2. Edit Products
- Update any field
- Replace images
- Change visibility settings

### 3. Security
- GitHub OAuth (no passwords!)
- Role-based permissions
- Audit logs for all actions
- Secure image uploads

## Roles Explained

| Role     | Can Do                                    |
|----------|-------------------------------------------|
| **Admin**   | Everything + manage users              |
| **Editor**  | Create, edit, delete products          |
| **Viewer**  | View products only (read-only)         |

**Important:** First user = Admin automatically!

## Common Tasks

### Add Your First Product

1. Go to Dashboard → "Add New Product"
2. Fill in:
   - Name: "Sapphire Star Ring"
   - Price: 899.00
   - Stock: 10
   - Category: Rings
3. Drag & drop product images
4. Click "Create Product"
5. Done! View at http://localhost:3000/products

### Change User Roles

```bash
# View users
cd backend
sqlite3 glitterai.db
SELECT id, username, role FROM admin_users;

# Promote user to admin
UPDATE admin_users SET role = 'admin' WHERE username = 'github_username';

# Demote to viewer
UPDATE admin_users SET role = 'viewer' WHERE username = 'github_username';

.quit
```

## Troubleshooting

**Can't login?**
- Check GitHub OAuth credentials in both `.env` files
- Verify callback URL: `http://localhost:3000/api/auth/callback/github`
- Both services must be running

**Images not showing?**
- Check `uploads` directory exists
- Verify backend is serving `/uploads` route
- Check browser console for errors

**Database errors?**
- Run: `python migrate_admin.py`
- Delete `glitterai.db` and re-run `init_db.py`

## Production Checklist

Before deploying to production:

- [ ] Change `SECRET_KEY` and `NEXTAUTH_SECRET` to secure random values
- [ ] Update GitHub OAuth app with production URLs
- [ ] Set `NEXTAUTH_URL` to your domain (e.g., `https://yourdomain.com`)
- [ ] Use PostgreSQL instead of SQLite
- [ ] Enable HTTPS only
- [ ] Set CORS to your domain only
- [ ] Review security settings in [ADMIN_SYSTEM_GUIDE.md](ADMIN_SYSTEM_GUIDE.md)

## Next Steps

1. Read the full guide: [ADMIN_SYSTEM_GUIDE.md](ADMIN_SYSTEM_GUIDE.md)
2. Explore API docs: http://localhost:8000/docs
3. Customize the design to match your brand
4. Add more products!

## Support

- Full documentation: [ADMIN_SYSTEM_GUIDE.md](ADMIN_SYSTEM_GUIDE.md)
- API reference: http://localhost:8000/docs
- Project issues: GitHub Issues

---

**Built with industry best practices:**
- OWASP Top 10 security compliance
- Enterprise-grade authentication
- Comprehensive audit logging
- Role-based access control
- Production-ready architecture
