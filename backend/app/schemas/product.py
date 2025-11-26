from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class CategoryBase(BaseModel):
    name: str
    slug: str
    description: Optional[str] = None


class CategoryCreate(CategoryBase):
    pass


class Category(CategoryBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ProductBase(BaseModel):
    name: str
    slug: str
    description: str
    price: float = Field(gt=0)
    material: Optional[str] = None
    category_id: int
    main_image: str
    images: Optional[str] = None
    stock: int = Field(default=0, ge=0)
    is_featured: bool = False
    is_bestseller: bool = False


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = Field(default=None, gt=0)
    material: Optional[str] = None
    category_id: Optional[int] = None
    main_image: Optional[str] = None
    images: Optional[str] = None
    stock: Optional[int] = Field(default=None, ge=0)
    is_featured: Optional[bool] = None
    is_bestseller: Optional[bool] = None


class Product(ProductBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    category: Optional[Category] = None

    class Config:
        from_attributes = True


# Alias for admin endpoints
ProductResponse = Product


class ProductList(BaseModel):
    products: List[Product]
    total: int
    page: int
    page_size: int
