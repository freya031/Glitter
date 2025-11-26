from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.product import Product, Category
from ..schemas.product import ProductCreate, ProductUpdate, CategoryCreate


class ProductService:
    @staticmethod
    def get_products(
        db: Session,
        skip: int = 0,
        limit: int = 100,
        category_id: Optional[int] = None,
        is_featured: Optional[bool] = None,
        is_bestseller: Optional[bool] = None,
    ) -> tuple[List[Product], int]:
        query = db.query(Product)

        if category_id:
            query = query.filter(Product.category_id == category_id)
        if is_featured is not None:
            query = query.filter(Product.is_featured == (1 if is_featured else 0))
        if is_bestseller is not None:
            query = query.filter(Product.is_bestseller == (1 if is_bestseller else 0))

        total = query.count()
        products = query.offset(skip).limit(limit).all()
        return products, total

    @staticmethod
    def get_product_by_id(db: Session, product_id: int) -> Optional[Product]:
        return db.query(Product).filter(Product.id == product_id).first()

    @staticmethod
    def get_product_by_slug(db: Session, slug: str) -> Optional[Product]:
        return db.query(Product).filter(Product.slug == slug).first()

    @staticmethod
    def create_product(db: Session, product: ProductCreate) -> Product:
        db_product = Product(
            **product.model_dump(exclude={"is_featured", "is_bestseller"}),
            is_featured=1 if product.is_featured else 0,
            is_bestseller=1 if product.is_bestseller else 0
        )
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def update_product(
        db: Session, product_id: int, product_update: ProductUpdate
    ) -> Optional[Product]:
        db_product = ProductService.get_product_by_id(db, product_id)
        if not db_product:
            return None

        update_data = product_update.model_dump(exclude_unset=True)

        # Handle boolean to integer conversion for SQLite
        if "is_featured" in update_data:
            update_data["is_featured"] = 1 if update_data["is_featured"] else 0
        if "is_bestseller" in update_data:
            update_data["is_bestseller"] = 1 if update_data["is_bestseller"] else 0

        for field, value in update_data.items():
            setattr(db_product, field, value)

        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def delete_product(db: Session, product_id: int) -> bool:
        db_product = ProductService.get_product_by_id(db, product_id)
        if not db_product:
            return False
        db.delete(db_product)
        db.commit()
        return True


class CategoryService:
    @staticmethod
    def get_categories(db: Session) -> List[Category]:
        return db.query(Category).all()

    @staticmethod
    def get_category_by_id(db: Session, category_id: int) -> Optional[Category]:
        return db.query(Category).filter(Category.id == category_id).first()

    @staticmethod
    def get_category_by_slug(db: Session, slug: str) -> Optional[Category]:
        return db.query(Category).filter(Category.slug == slug).first()

    @staticmethod
    def create_category(db: Session, category: CategoryCreate) -> Category:
        db_category = Category(**category.model_dump())
        db.add(db_category)
        db.commit()
        db.refresh(db_category)
        return db_category
