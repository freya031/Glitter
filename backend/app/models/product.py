from sqlalchemy import Column, Integer, String, Float, Text, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base

# Association table for product images
product_images = Table(
    'product_images',
    Base.metadata,
    Column('product_id', Integer, ForeignKey('products.id')),
    Column('image_path', String(500))
)


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    slug = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    products = relationship("Product", back_populates="category")


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    slug = Column(String(200), unique=True, nullable=False)
    description = Column(Text, nullable=False)
    price = Column(Float, nullable=False)
    material = Column(String(200), nullable=True)
    category_id = Column(Integer, ForeignKey("categories.id"))
    main_image = Column(String(500), nullable=False)
    images = Column(Text, nullable=True)  # JSON string of image paths
    stock = Column(Integer, default=0)
    is_featured = Column(Integer, default=0)  # 0 or 1 for SQLite boolean
    is_bestseller = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    category = relationship("Category", back_populates="products")
