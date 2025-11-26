from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ...core.database import get_db
from ...schemas import product as schemas
from ...services import CategoryService

router = APIRouter()


@router.get("/categories", response_model=List[schemas.Category])
def get_categories(db: Session = Depends(get_db)):
    """Get all categories"""
    return CategoryService.get_categories(db)


@router.get("/categories/{category_id}", response_model=schemas.Category)
def get_category(category_id: int, db: Session = Depends(get_db)):
    """Get a single category by ID"""
    category = CategoryService.get_category_by_id(db, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


@router.get("/categories/slug/{slug}", response_model=schemas.Category)
def get_category_by_slug(slug: str, db: Session = Depends(get_db)):
    """Get a single category by slug"""
    category = CategoryService.get_category_by_slug(db, slug)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category


@router.post("/categories", response_model=schemas.Category, status_code=201)
def create_category(
    category: schemas.CategoryCreate,
    db: Session = Depends(get_db),
):
    """Create a new category"""
    # Check if slug already exists
    existing = CategoryService.get_category_by_slug(db, category.slug)
    if existing:
        raise HTTPException(status_code=400, detail="Category with this slug already exists")

    return CategoryService.create_category(db, category)
