"""Initialize database with product data"""
import sys
import os
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal, engine, Base
from app.models.product import Product, Category
import json

# Product catalog based on image analysis
PRODUCTS_DATA = [
    {
        "name": "Purple Gemstone Pearl Stud Earrings",
        "slug": "purple-gemstone-pearl-stud-earrings",
        "description": "Exquisite stud earrings featuring lustrous pearls surrounded by purple gemstones and delicate smaller pearls. A perfect blend of elegance and sophistication.",
        "price": 299.00,
        "material": "Sterling Silver, Natural Pearls, Purple Gemstones",
        "category": "Earrings",
        "main_image": "/static/Weixin Image_20251113212856_269_292.jpg",
        "images": json.dumps([
            "/static/Weixin Image_20251113212856_269_292.jpg",
            "/static/Weixin Image_20251113212858_270_292.jpg",
            "/static/Weixin Image_20251113212900_271_292.jpg",
            "/static/Weixin Image_20251113212901_272_292.jpg",
        ]),
        "stock": 15,
        "is_featured": True,
        "is_bestseller": True,
    },
    {
        "name": "Sapphire Star Ring Set",
        "slug": "sapphire-star-ring-set",
        "description": "Elegant matching ring set featuring blue sapphires and diamond accents. The set includes a sleek band with star motif and an eternity-style ring with alternating sapphires and diamonds.",
        "price": 899.00,
        "material": "18K Gold Plated Sterling Silver, Blue Sapphires, Diamonds",
        "category": "Rings",
        "main_image": "/static/Weixin Image_20251113212905_274_292.jpg",
        "images": json.dumps([
            "/static/Weixin Image_20251113212905_274_292.jpg",
            "/static/Weixin Image_20251113212909_276_292.jpg",
            "/static/Weixin Image_20251113212907_275_292.jpg",
        ]),
        "stock": 8,
        "is_featured": True,
        "is_bestseller": True,
    },
    {
        "name": "Amethyst Bow Drop Earrings",
        "slug": "amethyst-bow-drop-earrings",
        "description": "Sophisticated drop earrings with purple amethyst gemstones arranged in an elegant bow design, complemented by pearl and diamond accents.",
        "price": 449.00,
        "material": "Sterling Silver, Amethyst, Pearls, Diamonds",
        "category": "Earrings",
        "main_image": "/static/Weixin Image_20251113212913_278_292.jpg",
        "images": json.dumps([
            "/static/Weixin Image_20251113212913_278_292.jpg",
            "/static/Weixin Image_20251113212915_279_292.jpg",
            "/static/Weixin Image_20251113212916_280_292.jpg",
        ]),
        "stock": 12,
        "is_featured": False,
        "is_bestseller": True,
    },
    {
        "name": "Ruby Flower Statement Ring",
        "slug": "ruby-flower-statement-ring",
        "description": "Breathtaking statement ring featuring a pear-shaped ruby centerpiece surrounded by pink sapphires and diamonds in an intricate flower design.",
        "price": 1899.00,
        "material": "18K White Gold, Ruby, Pink Sapphires, Diamonds",
        "category": "Rings",
        "main_image": "/static/Weixin Image_20251113212921_283_292.jpg",
        "images": json.dumps([
            "/static/Weixin Image_20251113212921_283_292.jpg",
            "/static/Weixin Image_20251113212922_284_292.jpg",
        ]),
        "stock": 5,
        "is_featured": True,
        "is_bestseller": False,
    },
    {
        "name": "Pearl & Diamond Cluster Bracelet",
        "slug": "pearl-diamond-cluster-bracelet",
        "description": "Luxurious bracelet featuring lustrous pearls interspersed with brilliant diamond clusters. Timeless elegance for any occasion.",
        "price": 1299.00,
        "material": "18K Gold, Natural Pearls, Diamonds",
        "category": "Bracelets",
        "main_image": "/static/Weixin Image_20251113212924_285_292.jpg",
        "images": json.dumps([
            "/static/Weixin Image_20251113212924_285_292.jpg",
            "/static/Weixin Image_20251113212919_282_292.jpg",
        ]),
        "stock": 6,
        "is_featured": True,
        "is_bestseller": False,
    },
    {
        "name": "Vintage Diamond Filigree Ring",
        "slug": "vintage-diamond-filigree-ring",
        "description": "Art Deco inspired ring with intricate filigree design encrusted with diamonds. A timeless piece that combines vintage charm with modern craftsmanship.",
        "price": 699.00,
        "material": "Sterling Silver, Diamonds",
        "category": "Rings",
        "main_image": "/static/Weixin Image_20251113212917_281_292.jpg",
        "images": json.dumps([
            "/static/Weixin Image_20251113212917_281_292.jpg",
        ]),
        "stock": 10,
        "is_featured": False,
        "is_bestseller": False,
    },
]

CATEGORIES_DATA = [
    {
        "name": "Earrings",
        "slug": "earrings",
        "description": "Elegant earrings from classic studs to statement drops",
    },
    {
        "name": "Rings",
        "slug": "rings",
        "description": "Exquisite rings for every occasion",
    },
    {
        "name": "Bracelets",
        "slug": "bracelets",
        "description": "Beautiful bracelets to adorn your wrist",
    },
    {
        "name": "Necklaces",
        "slug": "necklaces",
        "description": "Stunning necklaces to complete your look",
    },
]


def init_database():
    """Initialize database with categories and products"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        # Check if data already exists
        existing_categories = db.query(Category).count()
        if existing_categories > 0:
            print("Database already initialized. Skipping...")
            return

        print("Creating categories...")
        category_map = {}
        for cat_data in CATEGORIES_DATA:
            category = Category(**cat_data)
            db.add(category)
            db.flush()
            category_map[cat_data["name"]] = category.id

        db.commit()
        print(f"Created {len(CATEGORIES_DATA)} categories")

        print("Creating products...")
        for prod_data in PRODUCTS_DATA:
            category_name = prod_data.pop("category")
            is_featured = prod_data.pop("is_featured", False)
            is_bestseller = prod_data.pop("is_bestseller", False)
            product = Product(
                **prod_data,
                category_id=category_map[category_name],
                is_featured=1 if is_featured else 0,
                is_bestseller=1 if is_bestseller else 0,
            )
            db.add(product)

        db.commit()
        print(f"Created {len(PRODUCTS_DATA)} products")
        print("Database initialization complete!")

    except Exception as e:
        print(f"Error initializing database: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_database()
