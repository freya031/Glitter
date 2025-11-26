# GlitterAI - Luxury Jewelry E-Commerce Platform

A modern, high-performance e-commerce website for luxury jewelry, inspired by Safira's elegant design. Built with FastAPI and Next.js for optimal performance and developer experience.

## Features

### Customer-Facing Features
- **Luxury Minimalist Design**: Clean, elegant interface focusing on product showcase
- **Full Product Catalog**: Browse jewelry by categories (Earrings, Rings, Bracelets, Necklaces)
- **Product Detail Pages**: Multiple images, detailed descriptions, and material information
- **Featured & Bestseller Collections**: Curated product highlights
- **Responsive Design**: Optimized for all devices (mobile, tablet, desktop)
- **Fast Performance**: Server-side rendering with Next.js App Router
- **RESTful API**: Well-structured FastAPI backend with OpenAPI documentation

### 🎉 NEW: Admin Management System
- **No-Code Product Management**: Add, edit, delete products through intuitive web interface
- **GitHub OAuth Login**: Secure, passwordless authentication
- **Multi-Image Upload**: Drag-and-drop interface with automatic optimization
- **Role-Based Access**: Admin, Editor, and Viewer permissions
- **Audit Logging**: Track all changes for compliance
- **Enterprise Security**: OWASP Top 10 compliant

👉 **[Admin System Quick Start Guide](QUICK_START_ADMIN.md)**
📚 **[Complete Admin Documentation](ADMIN_SYSTEM_GUIDE.md)**

## Technology Stack

### Backend
- **FastAPI**: High-performance Python web framework
- **SQLAlchemy**: SQL toolkit and ORM
- **SQLite**: Lightweight database (production-ready for PostgreSQL/MySQL)
- **Pydantic**: Data validation using Python type annotations
- **Uvicorn**: ASGI server

### Frontend
- **Next.js 15**: React framework with App Router
- **TypeScript**: Type-safe JavaScript
- **Tailwind CSS**: Utility-first CSS framework
- **Axios**: HTTP client for API calls

## Project Structure

```
glitterai/
├── backend/
│   ├── app/
│   │   ├── api/           # API endpoints
│   │   ├── core/          # Configuration and database
│   │   ├── models/        # Database models
│   │   ├── schemas/       # Pydantic schemas
│   │   └── services/      # Business logic
│   ├── init_db.py         # Database initialization
│   ├── requirements.txt   # Python dependencies
│   └── .env               # Environment variables
├── frontend/
│   ├── app/               # Next.js pages (App Router)
│   ├── components/        # React components
│   ├── lib/               # API client and utilities
│   ├── types/             # TypeScript type definitions
│   └── package.json       # Node dependencies
└── doc/                   # Product images
```

## Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- npm or yarn

### 1. Setup Backend

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Initialize database with sample data
python init_db.py

# Start the backend server
uvicorn app.main:app --reload --port 8000
```

The API will be available at http://localhost:8000
API documentation: http://localhost:8000/docs

### 2. Setup Frontend

```bash
# Open a new terminal and navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

The website will be available at http://localhost:3000

## Product Catalog

The initial database includes 6 premium jewelry products:

1. **Purple Gemstone Pearl Stud Earrings** - $299
2. **Sapphire Star Ring Set** - $899
3. **Amethyst Bow Drop Earrings** - $449
4. **Ruby Flower Statement Ring** - $1,899
5. **Pearl & Diamond Cluster Bracelet** - $1,299
6. **Vintage Diamond Filigree Ring** - $699

All products feature:
- Multiple high-quality product images
- Detailed descriptions
- Material specifications
- Stock tracking
- Featured/Bestseller badges

## API Endpoints

### Products
- `GET /api/v1/products` - List all products (with filters)
- `GET /api/v1/products/{id}` - Get product by ID
- `GET /api/v1/products/slug/{slug}` - Get product by slug
- `POST /api/v1/products` - Create product
- `PUT /api/v1/products/{id}` - Update product
- `DELETE /api/v1/products/{id}` - Delete product

### Categories
- `GET /api/v1/categories` - List all categories
- `GET /api/v1/categories/{id}` - Get category by ID
- `GET /api/v1/categories/slug/{slug}` - Get category by slug
- `POST /api/v1/categories` - Create category

## Development

### Backend Development
```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

### Frontend Development
```bash
cd frontend
npm run dev
```

### Build for Production

Backend:
```bash
# The backend is production-ready as-is
# For deployment, consider using gunicorn or uvicorn with --workers
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

Frontend:
```bash
cd frontend
npm run build
npm start
```

## Environment Variables

### Backend (.env)
```
DATABASE_URL=sqlite:///./glitterai.db
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

## Design Inspiration

The design is inspired by [Safira](https://safira.com/) and features:
- Luxury minimalist aesthetic
- Ample whitespace for focus on products
- Sophisticated typography (Playfair Display for headings, Inter for body)
- Clean product cards with hover effects
- Responsive navigation
- Professional footer with multiple sections

## Future Enhancements

- Shopping cart with local storage
- User authentication and accounts (customer-facing)
- Checkout and payment integration
- Order management
- Product reviews and ratings
- Wishlist functionality
- Search with filters
- Email notifications
- Multi-language support
- ~~Admin dashboard~~ ✅ **COMPLETED**

## License

Proprietary - All rights reserved

## Contact

For investor inquiries or questions, please contact the development team.
