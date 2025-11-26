"""Admin endpoints for product management with RBAC"""
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form, Request
from sqlalchemy.orm import Session
from typing import List, Optional
import json
import os
from ...core.database import get_db
from ...core.security import require_editor, require_viewer, get_current_user
from ...core.config import settings
from ...models.admin import AdminUser, AuditLog
from ...models.product import Product, Category
from ...schemas.product import ProductResponse, ProductCreate, ProductUpdate
from ...services.upload_service import UploadService

router = APIRouter()


def log_action(
    db: Session,
    user: AdminUser,
    action: str,
    resource_type: str,
    resource_id: Optional[int],
    details: str,
    request: Request
):
    """Helper to log admin actions"""
    audit_log = AuditLog(
        user_id=user.id,
        action=action,
        resource_type=resource_type,
        resource_id=resource_id,
        details=details,
        ip_address=request.client.host if request.client else None,
        user_agent=request.headers.get("user-agent", "")[:500]
    )
    db.add(audit_log)
    db.commit()


@router.get("/products", response_model=List[ProductResponse])
async def list_products_admin(
    skip: int = 0,
    limit: int = 100,
    category_id: Optional[int] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(require_viewer)
):
    """List all products (admin view with all fields)"""
    query = db.query(Product)

    if category_id:
        query = query.filter(Product.category_id == category_id)

    if search:
        search_term = f"%{search}%"
        query = query.filter(
            (Product.name.ilike(search_term)) |
            (Product.description.ilike(search_term))
        )

    products = query.offset(skip).limit(limit).all()
    return products


@router.post("/products", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
async def create_product_admin(
    request: Request,
    name: str = Form(...),
    slug: str = Form(...),
    description: str = Form(...),
    price: float = Form(...),
    material: str = Form(...),
    category_id: int = Form(...),
    stock: int = Form(0),
    is_featured: bool = Form(False),
    is_bestseller: bool = Form(False),
    main_image: UploadFile = File(...),
    additional_images: List[UploadFile] = File(None),
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(require_editor)
):
    """
    Create new product with image uploads

    Security:
    - Requires EDITOR or ADMIN role
    - Validates image uploads
    - Logs action in audit log
    """
    # Check if slug already exists
    existing = db.query(Product).filter(Product.slug == slug).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Product with slug '{slug}' already exists"
        )

    # Validate category exists
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category {category_id} not found"
        )

    try:
        # Create upload directory
        upload_dir = os.path.join(settings.UPLOAD_DIR, "products")

        # Save main image
        main_image_filename = await UploadService.save_upload_file(main_image, upload_dir)
        main_image_path = f"/uploads/products/{main_image_filename}"

        # Optimize main image
        await UploadService.optimize_image(os.path.join(upload_dir, main_image_filename))

        # Save additional images
        image_paths = [main_image_path]
        if additional_images:
            for img_file in additional_images:
                if img_file.filename:  # Skip empty files
                    img_filename = await UploadService.save_upload_file(img_file, upload_dir)
                    await UploadService.optimize_image(os.path.join(upload_dir, img_filename))
                    image_paths.append(f"/uploads/products/{img_filename}")

        # Create product
        product = Product(
            name=name,
            slug=slug,
            description=description,
            price=price,
            material=material,
            category_id=category_id,
            main_image=main_image_path,
            images=json.dumps(image_paths),
            stock=stock,
            is_featured=1 if is_featured else 0,
            is_bestseller=1 if is_bestseller else 0
        )

        db.add(product)
        db.commit()
        db.refresh(product)

        # Log action
        log_action(
            db, current_user, "CREATE", "product", product.id,
            f"Created product: {name}",
            request
        )

        return product

    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create product: {str(e)}"
        )


@router.put("/products/{product_id}", response_model=ProductResponse)
async def update_product_admin(
    request: Request,
    product_id: int,
    name: Optional[str] = Form(None),
    slug: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    price: Optional[float] = Form(None),
    material: Optional[str] = Form(None),
    category_id: Optional[int] = Form(None),
    stock: Optional[int] = Form(None),
    is_featured: Optional[bool] = Form(None),
    is_bestseller: Optional[bool] = Form(None),
    main_image: Optional[UploadFile] = File(None),
    additional_images: List[UploadFile] = File(None),
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(require_editor)
):
    """Update product (EDITOR+ role required)"""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product {product_id} not found"
        )

    changes = []

    # Update text fields
    if name is not None:
        product.name = name
        changes.append(f"name: {name}")
    if slug is not None:
        # Check slug uniqueness
        existing = db.query(Product).filter(
            Product.slug == slug,
            Product.id != product_id
        ).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Slug '{slug}' already in use"
            )
        product.slug = slug
        changes.append(f"slug: {slug}")
    if description is not None:
        product.description = description
        changes.append("description updated")
    if price is not None:
        product.price = price
        changes.append(f"price: {price}")
    if material is not None:
        product.material = material
        changes.append(f"material: {material}")
    if category_id is not None:
        product.category_id = category_id
        changes.append(f"category_id: {category_id}")
    if stock is not None:
        product.stock = stock
        changes.append(f"stock: {stock}")
    if is_featured is not None:
        product.is_featured = 1 if is_featured else 0
        changes.append(f"is_featured: {is_featured}")
    if is_bestseller is not None:
        product.is_bestseller = 1 if is_bestseller else 0
        changes.append(f"is_bestseller: {is_bestseller}")

    # Update images if provided
    upload_dir = os.path.join(settings.UPLOAD_DIR, "products")
    if main_image and main_image.filename:
        # Delete old main image
        old_image = product.main_image.split('/')[-1]
        await UploadService.delete_file(old_image, upload_dir)

        # Save new main image
        main_image_filename = await UploadService.save_upload_file(main_image, upload_dir)
        await UploadService.optimize_image(os.path.join(upload_dir, main_image_filename))
        product.main_image = f"/uploads/products/{main_image_filename}"
        changes.append("main_image updated")

    if additional_images:
        # Parse existing images
        existing_images = json.loads(product.images) if product.images else []
        # Keep main image, add new ones
        new_images = [product.main_image]

        for img_file in additional_images:
            if img_file.filename:
                img_filename = await UploadService.save_upload_file(img_file, upload_dir)
                await UploadService.optimize_image(os.path.join(upload_dir, img_filename))
                new_images.append(f"/uploads/products/{img_filename}")

        product.images = json.dumps(new_images)
        changes.append(f"added {len(additional_images)} images")

    db.commit()
    db.refresh(product)

    # Log action
    log_action(
        db, current_user, "UPDATE", "product", product_id,
        f"Updated product: {', '.join(changes)}",
        request
    )

    return product


@router.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product_admin(
    request: Request,
    product_id: int,
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(require_editor)
):
    """Delete product (EDITOR+ role required)"""
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product {product_id} not found"
        )

    product_name = product.name

    # Delete associated images
    upload_dir = os.path.join(settings.UPLOAD_DIR, "products")
    if product.images:
        image_paths = json.loads(product.images)
        for img_path in image_paths:
            filename = img_path.split('/')[-1]
            await UploadService.delete_file(filename, upload_dir)

    db.delete(product)
    db.commit()

    # Log action
    log_action(
        db, current_user, "DELETE", "product", product_id,
        f"Deleted product: {product_name}",
        request
    )

    return None


@router.post("/upload", status_code=status.HTTP_201_CREATED)
async def upload_image(
    image: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: AdminUser = Depends(require_editor)
):
    """
    Upload single image (for rich text editor, etc.)

    Returns image URL
    """
    upload_dir = os.path.join(settings.UPLOAD_DIR, "images")

    try:
        filename = await UploadService.save_upload_file(image, upload_dir)
        await UploadService.optimize_image(os.path.join(upload_dir, filename))

        return {
            "url": f"/uploads/images/{filename}",
            "filename": filename
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Upload failed: {str(e)}"
        )
