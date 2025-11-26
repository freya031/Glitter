# GlitterAI - Static Frontend Version (Vercel)

> Pure frontend deployment version - No backend required!

This is a simplified, static version of the GlitterAI luxury jewelry e-commerce platform, optimized for Vercel deployment.

## Features

- ✅ **Pure Frontend** - No backend server needed
- ✅ **Static Data** - Products and categories stored in JSON files
- ✅ **Fast Deployment** - Deploy to Vercel in seconds
- ✅ **Same UI** - Identical user experience as full-stack version
- ✅ **SEO Optimized** - Server-side rendering with Next.js
- ✅ **Cost Effective** - Free hosting on Vercel

## What's Different

| Feature | Full Version | Static Version |
|---------|--------------|----------------|
| Backend API | ✅ FastAPI | ❌ Not needed |
| Database | ✅ SQLite/PostgreSQL | ❌ Static JSON |
| Admin System | ✅ GitHub OAuth | ❌ Not included |
| Product Updates | ✅ Real-time via admin | Manual JSON edit |
| Deployment | Railway/Render + Vercel | Vercel only |

## Quick Deploy to Vercel

### Method 1: One-Click Deploy

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/YOUR_USERNAME/glitterai/tree/glitterai_vercel)

### Method 2: Manual Deploy

```bash
# Install Vercel CLI
npm i -g vercel

# Navigate to frontend directory
cd frontend

# Deploy
vercel

# Follow the prompts:
# - Link to existing project? No
# - Project name: glitterai
# - Directory: ./
# - Override settings? No

# Production deployment
vercel --prod
```

### Method 3: Git Integration

1. Push this branch to GitHub:
   ```bash
   git push origin glitterai_vercel
   ```

2. Go to [vercel.com](https://vercel.com)
3. Click "Import Project"
4. Select your repository
5. Select branch: `glitterai_vercel`
6. Framework: Next.js
7. Root Directory: `frontend`
8. Click "Deploy"

## Local Development

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev

# Open http://localhost:3000
```

## Updating Products

To add or edit products, modify the JSON files:

### Add New Product

Edit `frontend/data/products.json`:

```json
{
  "id": 7,
  "name": "New Product Name",
  "slug": "new-product-name",
  "description": "Product description here",
  "price": 599.00,
  "material": "Gold, Diamonds",
  "category_id": 2,
  "main_image": "/images/products/new-product.jpg",
  "images": ["/images/products/new-product.jpg"],
  "stock": 10,
  "is_featured": false,
  "is_bestseller": false,
  "created_at": "2025-11-14T00:00:00Z"
}
```

### Add Product Images

1. Add images to `frontend/public/images/products/`
2. Reference them in the JSON file as `/images/products/filename.jpg`

### Add New Category

Edit `frontend/data/categories.json`:

```json
{
  "id": 5,
  "name": "New Category",
  "slug": "new-category",
  "description": "Category description",
  "created_at": "2025-11-14T00:00:00Z"
}
```

## Environment Variables

No environment variables needed for basic deployment!

For advanced features (analytics, etc.), create `.env.local`:

```env
NEXT_PUBLIC_GOOGLE_ANALYTICS_ID=your-ga-id
```

## Project Structure

```
frontend/
├── app/                # Next.js pages
├── components/         # React components
├── data/              # Static JSON data
│   ├── products.json  # Product catalog
│   └── categories.json # Category list
├── lib/
│   └── staticApi.ts   # Static data API
├── public/
│   └── images/        # Product images
└── types/             # TypeScript types
```

## Migrating Back to Full Stack

If you want to upgrade to the full-stack version with backend and admin panel:

```bash
# Switch to main branch
git checkout main

# See full documentation
cat ADMIN_SYSTEM_GUIDE.md
```

## Performance

- **Static Generation** - Pages are pre-rendered at build time
- **Edge Caching** - Content delivered from Vercel's global CDN
- **Fast Load Times** - No database queries needed
- **Lighthouse Score** - 90+ on all metrics

## Limitations

- ❌ No admin panel (edit JSON files directly)
- ❌ No real-time inventory
- ❌ No database
- ❌ Products must be added manually

## When to Upgrade

Consider upgrading to the full-stack version when you need:

- Real-time inventory management
- Non-technical admin users
- Frequent product updates
- User accounts
- Order processing
- Shopping cart with checkout

## Support

For the full-stack version with admin system, see:
- [QUICK_START_ADMIN.md](QUICK_START_ADMIN.md) (on main branch)
- [ADMIN_SYSTEM_GUIDE.md](ADMIN_SYSTEM_GUIDE.md) (on main branch)

## License

Proprietary - All rights reserved

---

**Perfect for**: Portfolios, demos, MVPs, static catalogs
**Upgrade to full stack when**: You need frequent updates, admin panel, or backend features
