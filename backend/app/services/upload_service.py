"""File upload service with security validations"""
import os
import hashlib
import uuid
from typing import Optional, List
from pathlib import Path
from fastapi import UploadFile, HTTPException, status
from PIL import Image
import aiofiles
from ..core.config import settings


class UploadService:
    """Service for handling secure file uploads"""

    # Allowed MIME types
    ALLOWED_TYPES = {
        "image/jpeg": [".jpg", ".jpeg"],
        "image/png": [".png"],
        "image/webp": [".webp"],
    }

    # Max file size (10MB)
    MAX_SIZE = 10 * 1024 * 1024

    @staticmethod
    def validate_file_type(file: UploadFile) -> bool:
        """Validate file MIME type"""
        if file.content_type not in UploadService.ALLOWED_TYPES:
            return False
        return True

    @staticmethod
    def validate_file_extension(filename: str, content_type: str) -> bool:
        """Validate file extension matches content type"""
        ext = Path(filename).suffix.lower()
        allowed_exts = UploadService.ALLOWED_TYPES.get(content_type, [])
        return ext in allowed_exts

    @staticmethod
    async def validate_image_content(file_path: str) -> bool:
        """Validate that file is actually an image using PIL"""
        try:
            with Image.open(file_path) as img:
                img.verify()  # Verify it's an image
            return True
        except Exception:
            return False

    @staticmethod
    def generate_unique_filename(original_filename: str) -> str:
        """Generate unique filename to prevent collisions"""
        ext = Path(original_filename).suffix.lower()
        unique_id = uuid.uuid4().hex
        return f"{unique_id}{ext}"

    @staticmethod
    async def save_upload_file(file: UploadFile, upload_dir: str) -> str:
        """
        Save uploaded file securely

        Security measures:
        1. Validate MIME type
        2. Validate file extension
        3. Check file size
        4. Generate unique filename
        5. Verify image content with PIL
        6. Store in safe directory
        """
        # Validate MIME type
        if not UploadService.validate_file_type(file):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid file type. Allowed: {list(UploadService.ALLOWED_TYPES.keys())}"
            )

        # Validate extension
        if not UploadService.validate_file_extension(file.filename, file.content_type):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="File extension does not match content type"
            )

        # Create upload directory if not exists
        os.makedirs(upload_dir, exist_ok=True)

        # Generate unique filename
        new_filename = UploadService.generate_unique_filename(file.filename)
        file_path = os.path.join(upload_dir, new_filename)

        # Save file
        try:
            async with aiofiles.open(file_path, 'wb') as f:
                content = await file.read()

                # Check file size
                if len(content) > UploadService.MAX_SIZE:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail=f"File too large. Max size: {UploadService.MAX_SIZE / (1024*1024)}MB"
                    )

                await f.write(content)

            # Validate image content
            if not await UploadService.validate_image_content(file_path):
                os.remove(file_path)
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Invalid image file"
                )

            return new_filename

        except HTTPException:
            raise
        except Exception as e:
            # Clean up on error
            if os.path.exists(file_path):
                os.remove(file_path)
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to save file: {str(e)}"
            )

    @staticmethod
    async def delete_file(filename: str, upload_dir: str) -> bool:
        """Delete file from upload directory"""
        file_path = os.path.join(upload_dir, filename)
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                return True
            return False
        except Exception:
            return False

    @staticmethod
    async def optimize_image(file_path: str, max_width: int = 1920, quality: int = 85):
        """Optimize image size and quality"""
        try:
            with Image.open(file_path) as img:
                # Convert RGBA to RGB if necessary
                if img.mode in ('RGBA', 'LA', 'P'):
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    if img.mode == 'P':
                        img = img.convert('RGBA')
                    background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                    img = background

                # Resize if too large
                if img.width > max_width:
                    ratio = max_width / img.width
                    new_height = int(img.height * ratio)
                    img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)

                # Save optimized
                img.save(file_path, quality=quality, optimize=True)

        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to optimize image: {str(e)}"
            )
