# GlitterAI Admin System Guide

## Overview

The GlitterAI Admin System is an enterprise-grade content management solution that allows non-technical users to manage the jewelry e-commerce platform through a secure, intuitive web interface.

## Features

### ✅ Security & Authentication
- **GitHub OAuth 2.0** - No passwords, secure single sign-on
- **Role-Based Access Control (RBAC)** - Three permission levels
- **JWT Token Authentication** - Secure API access
- **Audit Logging** - Track all admin actions
- **CSRF Protection** - Prevent cross-site request forgery
- **Input Validation** - SQL injection & XSS prevention

### ✅ Product Management
- **Full CRUD Operations** - Create, Read, Update, Delete products
- **Multi-Image Upload** - Drag & drop with preview
- **Automatic Image Optimization** - Resize and compress images
- **File Type Validation** - Only allow safe image formats
- **Bulk Operations** - Manage multiple products efficiently
- **Search & Filter** - Find products quickly

### ✅ User Experience
- **Responsive Design** - Works on desktop, tablet, mobile
- **Real-time Previews** - See changes before saving
- **Auto-slug Generation** - SEO-friendly URLs
- **Form Validation** - Prevent errors before submission
- **Loading States** - Clear feedback on operations

## Architecture

### Tech Stack

**Backend:**
- FastAPI - Modern Python API framework
- SQLAlchemy - ORM for database operations
- SQLite - Development database (PostgreSQL recommended for production)
- Pydantic - Data validation
- Python-JOSE - JWT token handling
- Pillow - Image processing
- Httpx - Async HTTP client for GitHub API

**Frontend:**
- Next.js 15 - React framework with App Router
- NextAuth.js - Authentication solution
- TypeScript - Type-safe code
- TailwindCSS - Utility-first styling
- React Hook Form - Form management
- React Dropzone - File uploads
- SWR - Data fetching

### Security Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        User Browser                          │
└─────────────────┬───────────────────────────────────────────┘
                  │ 1. Click "Login with GitHub"
                  ▼
┌─────────────────────────────────────────────────────────────┐
│                      GitHub OAuth                            │
│  - User authorizes app                                       │
│  - GitHub returns authorization code                         │
└─────────────────┬───────────────────────────────────────────┘
                  │ 2. Auth code
                  ▼
┌─────────────────────────────────────────────────────────────┐
│                   Backend API (FastAPI)                      │
│  - Exchange code for GitHub access token                     │
│  - Fetch user info from GitHub                              │
│  - Create/update user in database                           │
│  - Generate JWT token                                        │
└─────────────────┬───────────────────────────────────────────┘
                  │ 3. JWT token
                  ▼
┌─────────────────────────────────────────────────────────────┐
│                  Frontend (Next.js)                          │
│  - Store token in session                                    │
│  - Include token in all API requests                        │
│  - Check permissions before showing UI                       │
└─────────────────────────────────────────────────────────────┘
```

### Permission Levels

| Role   | View Products | Create Products | Edit Products | Delete Products | Manage Users |
|--------|---------------|-----------------|---------------|-----------------|--------------|
| Viewer | ✅            | ❌              | ❌            | ❌              | ❌           |
| Editor | ✅            | ✅              | ✅            | ✅              | ❌           |
| Admin  | ✅            | ✅              | ✅            | ✅              | ✅           |

**Important:** The first user to login automatically becomes an ADMIN. All subsequent users are VIEWER by default and must be promoted by an admin.

## Setup Instructions

### 1. GitHub OAuth App Setup

1. Go to https://github.com/settings/developers
2. Click "New OAuth App"
3. Fill in the form:
   - **Application name:** GlitterAI Admin (or your choice)
   - **Homepage URL:** `http://localhost:3000` (development)
   - **Authorization callback URL:** `http://localhost:3000/api/auth/callback/github`
4. Click "Register application"
5. Copy the **Client ID**
6. Generate a **Client Secret** and copy it

### 2. Backend Configuration

```bash
# Navigate to backend directory
cd backend

# Copy environment template
cp .env.example .env

# Edit .env file and add your GitHub OAuth credentials
nano .env
```

Update these values in `.env`:
```env
GITHUB_CLIENT_ID=your_actual_github_client_id
GITHUB_CLIENT_SECRET=your_actual_github_client_secret
SECRET_KEY=generate-a-random-secret-key-here
```

Generate a secure secret key:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 3. Frontend Configuration

```bash
# Navigate to frontend directory
cd frontend

# Copy environment template
cp .env.example .env.local

# Edit .env.local file
nano .env.local
```

Update these values in `.env.local`:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=generate-another-random-secret-here
GITHUB_CLIENT_ID=same_as_backend
GITHUB_CLIENT_SECRET=same_as_backend
```

### 4. Install Dependencies

**Backend:**
```bash
cd backend
pip install -r requirements.txt
```

**Frontend:**
```bash
cd frontend
npm install
```

### 5. Database Migration

Run the migration script to create admin tables:
```bash
cd backend
python migrate_admin.py
```

This will create:
- `admin_users` table - Store GitHub user information
- `audit_logs` table - Track all admin actions

### 6. Start the Services

**Backend:**
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
uvicorn app.main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm run dev
```

### 7. Access the Admin Panel

1. Open browser: `http://localhost:3000/admin/login`
2. Click "Sign in with GitHub"
3. Authorize the application
4. You'll be redirected to the admin dashboard

## Usage Guide

### Creating a New Product

1. Navigate to **Admin Dashboard** → **Add New Product**
2. Fill in the form:
   - **Product Name:** Display name (e.g., "Purple Gemstone Pearl Earrings")
   - **Slug:** Auto-generated URL-friendly name (editable)
   - **Description:** Detailed product description
   - **Price:** Dollar amount (e.g., 299.00)
   - **Stock:** Number of items available
   - **Category:** Select from dropdown
   - **Material:** Optional material description
   - **Featured:** Check to show on homepage
   - **Bestseller:** Check to add bestseller badge

3. Upload Images:
   - **Main Image:** Drag & drop or click to upload (required)
   - **Additional Images:** Upload multiple images for gallery

4. Click **Create Product**

### Editing a Product

1. Go to **Admin Dashboard** → **Manage Products**
2. Find the product in the table
3. Click **Edit** button
4. Modify any fields
5. Upload new images if needed (old images will be replaced)
6. Click **Save Changes**

### Deleting a Product

1. Go to **Manage Products**
2. Find the product
3. Click **Delete** button
4. Confirm deletion
5. Product and all associated images will be removed

### Managing Users (Admin Only)

Currently, user role management is done through direct database access. A UI will be added in future versions.

To change a user's role:
```bash
cd backend
sqlite3 glitterai.db
UPDATE admin_users SET role = 'admin' WHERE github_id = 'GITHUB_USER_ID';
.quit
```

## API Documentation

Once the backend is running, visit:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

### Key Endpoints

**Authentication:**
- `POST /api/v1/auth/github/callback` - Exchange OAuth code for JWT
- `GET /api/v1/auth/me` - Get current user info
- `GET /api/v1/auth/github/login-url` - Get GitHub login URL

**Products (Admin):**
- `GET /api/v1/admin/products` - List all products
- `POST /api/v1/admin/products` - Create product (with file upload)
- `PUT /api/v1/admin/products/{id}` - Update product
- `DELETE /api/v1/admin/products/{id}` - Delete product

**Image Upload:**
- `POST /api/v1/admin/upload` - Upload single image

## Security Best Practices

### For Production Deployment

1. **Use HTTPS Only**
   ```env
   NEXTAUTH_URL=https://yourdomain.com
   ```

2. **Use PostgreSQL Instead of SQLite**
   ```env
   DATABASE_URL=postgresql://user:password@host:5432/dbname
   ```

3. **Set Strong Secret Keys**
   ```bash
   # Generate unique keys
   openssl rand -hex 32
   ```

4. **Enable CORS Only for Your Domain**
   ```env
   CORS_ORIGINS=https://yourdomain.com
   ```

5. **Use Environment Variables (Never Commit Secrets)**
   - Add `.env` to `.gitignore`
   - Use environment variables in deployment platform

6. **Set Up Rate Limiting**
   - Already implemented with `slowapi`
   - Configure in production reverse proxy (nginx, etc.)

7. **Regular Security Audits**
   - Review audit logs regularly
   - Monitor for suspicious activity
   - Keep dependencies updated

## File Upload Security

The system implements multiple layers of security for file uploads:

1. **MIME Type Validation** - Only allow image types
2. **Extension Validation** - Verify extension matches MIME type
3. **Content Validation** - Use PIL to verify actual image content
4. **Size Limits** - Maximum 10MB per file
5. **Unique Filenames** - Prevent path traversal attacks
6. **Image Optimization** - Reduce file size, remove metadata
7. **Safe Storage** - Store outside web root, serve through controlled endpoint

## Troubleshooting

### "Failed to exchange code for token"
- Check GitHub OAuth credentials in `.env`
- Verify callback URL matches GitHub app settings
- Ensure both backend and frontend use same credentials

### "Could not validate credentials"
- JWT token expired - login again
- SECRET_KEY changed - all users must re-login
- Check backend logs for details

### Images not displaying
- Verify upload directory exists and has write permissions
- Check `/uploads` route is mounted correctly
- Ensure NEXT_PUBLIC_API_URL is correct in frontend

### Database errors
- Run migration: `python migrate_admin.py`
- Check database file permissions
- For production, ensure PostgreSQL connection is valid

### CORS errors
- Add frontend URL to CORS_ORIGINS in backend `.env`
- Restart backend after changing environment variables

## Maintenance

### Viewing Audit Logs

Audit logs track all admin actions for security compliance:

```bash
cd backend
sqlite3 glitterai.db
SELECT * FROM audit_logs ORDER BY created_at DESC LIMIT 20;
.quit
```

### Backup Database

```bash
# SQLite backup
cp glitterai.db glitterai_backup_$(date +%Y%m%d).db

# PostgreSQL backup
pg_dump dbname > backup_$(date +%Y%m%d).sql
```

### Cleanup Old Images

```bash
# List unused images (manual verification needed)
cd uploads/products
ls -lh

# Remove specific file
rm filename.jpg
```

## Future Enhancements

- [ ] User management UI (promote/demote roles)
- [ ] Bulk product import/export (CSV/Excel)
- [ ] Image CDN integration (Cloudflare R2, AWS S3)
- [ ] Product categories management UI
- [ ] Analytics dashboard
- [ ] Email notifications for admin actions
- [ ] Product variants (sizes, colors)
- [ ] Inventory tracking
- [ ] Order management
- [ ] Customer management

## Support

For issues or questions:
1. Check this documentation
2. Review API docs at `/docs`
3. Check application logs
4. Create an issue on GitHub

## License

This admin system is part of the GlitterAI project. All rights reserved.
