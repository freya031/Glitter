"""Authentication service for GitHub OAuth"""
import httpx
from datetime import datetime
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from typing import Optional, Dict, Any
from ..models.admin import AdminUser, UserRole, AuditLog
from ..core.security import create_access_token
from ..core.config import settings


class AuthService:
    """Service for handling GitHub OAuth authentication"""

    GITHUB_API_URL = "https://api.github.com"
    GITHUB_OAUTH_URL = "https://github.com/login/oauth"

    @staticmethod
    async def exchange_code_for_token(code: str) -> str:
        """Exchange GitHub OAuth code for access token"""
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{AuthService.GITHUB_OAUTH_URL}/access_token",
                json={
                    "client_id": settings.GITHUB_CLIENT_ID,
                    "client_secret": settings.GITHUB_CLIENT_SECRET,
                    "code": code,
                },
                headers={"Accept": "application/json"},
            )

            if response.status_code != 200:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Failed to exchange code for token"
                )

            data = response.json()
            if "access_token" not in data:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="No access token in response"
                )

            return data["access_token"]

    @staticmethod
    async def get_github_user(access_token: str) -> Dict[str, Any]:
        """Get GitHub user information"""
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{AuthService.GITHUB_API_URL}/user",
                headers={
                    "Authorization": f"Bearer {access_token}",
                    "Accept": "application/json",
                },
            )

            if response.status_code != 200:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Failed to get user information"
                )

            return response.json()

    @staticmethod
    def get_or_create_user(
        db: Session,
        github_user: Dict[str, Any],
        ip_address: Optional[str] = None
    ) -> AdminUser:
        """Get existing user or create new one from GitHub data"""
        github_id = str(github_user["id"])

        # Check if user exists
        user = db.query(AdminUser).filter(AdminUser.github_id == github_id).first()

        if user:
            # Update last login and user info
            user.last_login = datetime.utcnow()
            user.username = github_user["login"]
            user.email = github_user.get("email")
            user.avatar_url = github_user.get("avatar_url")
        else:
            # Create new user with VIEWER role by default
            # IMPORTANT: First user becomes ADMIN, others are VIEWER
            existing_users_count = db.query(AdminUser).count()
            default_role = UserRole.ADMIN if existing_users_count == 0 else UserRole.VIEWER

            user = AdminUser(
                github_id=github_id,
                username=github_user["login"],
                email=github_user.get("email"),
                avatar_url=github_user.get("avatar_url"),
                role=default_role,
                is_active=1,
                last_login=datetime.utcnow()
            )
            db.add(user)

            # Log user creation
            audit_log = AuditLog(
                user_id=0,  # System action
                action="CREATE",
                resource_type="admin_user",
                resource_id=None,
                details=f"New user registered: {github_user['login']}",
                ip_address=ip_address
            )
            db.add(audit_log)

        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def create_user_token(user: AdminUser) -> str:
        """Create JWT token for user"""
        token_data = {
            "sub": user.id,
            "username": user.username,
            "role": user.role.value,
        }
        return create_access_token(token_data)
