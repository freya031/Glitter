from fastapi import APIRouter
from .endpoints import products, categories, auth, admin_products

api_router = APIRouter()

# Public endpoints
api_router.include_router(products.router, tags=["products"])
api_router.include_router(categories.router, tags=["categories"])

# Admin endpoints (require authentication)
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(admin_products.router, prefix="/admin", tags=["admin"])
