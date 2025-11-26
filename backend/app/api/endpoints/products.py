from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from ...core.database import get_db
from ...schemas import product as schemas
from ...services import ProductService

router = APIRouter()


@router.get("/products", response_model=schemas.ProductList)
def get_products(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    category_id: Optional[int] = None,
    is_featured: Optional[bool] = None,
    is_bestseller: Optional[bool] = None,
    db: Session = Depends(get_db),
):
    """Get all products with optional filtering"""
    products, total = ProductService.get_products(
        db, skip=skip, limit=limit, category_id=category_id,
        is_featured=is_featured, is_bestseller=is_bestseller
    )
    return {
        "products": products,
        "total": total,
        "page": skip // limit + 1,
        "page_size": limit,
    }


@router.get("/products/{product_id}", response_model=schemas.Product)
def get_product(product_id: int, db: Session = Depends(get_db)):
    """Get a single product by ID"""
    product = ProductService.get_product_by_id(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.get("/products/slug/{slug}", response_model=schemas.Product)
def get_product_by_slug(slug: str, db: Session = Depends(get_db)):
    """Get a single product by slug"""
    product = ProductService.get_product_by_slug(db, slug)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.post("/products", response_model=schemas.Product, status_code=201)
def create_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db),
):
    """Create a new product"""
    # Check if slug already exists
    existing = ProductService.get_product_by_slug(db, product.slug)
    if existing:
        raise HTTPException(status_code=400, detail="Product with this slug already exists")

    return ProductService.create_product(db, product)


@router.put("/products/{product_id}", response_model=schemas.Product)
def update_product(
    product_id: int,
    product: schemas.ProductUpdate,
    db: Session = Depends(get_db),
):
    """Update a product"""
    updated_product = ProductService.update_product(db, product_id, product)
    if not updated_product:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated_product


@router.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    """Delete a product"""
    success = ProductService.delete_product(db, product_id)
    if not success:
        raise HTTPException(status_code=404, detail="Product not found")
    return None
