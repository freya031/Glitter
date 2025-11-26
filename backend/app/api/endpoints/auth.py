"""Authentication endpoints for GitHub OAuth"""
from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from typing import Dict, Any
from ...core.database import get_db
from ...core.security import get_current_user
from ...schemas.admin import TokenResponse, AdminUserResponse
from ...services.auth_service import AuthService
from ...models.admin import AdminUser
from pydantic import BaseModel

router = APIRouter()


class GitHubCallbackRequest(BaseModel):
    """Request body for GitHub OAuth callback"""
    code: str


@router.post("/github/callback", response_model=TokenResponse)
async def github_callback(
    request: Request,
    callback_data: GitHubCallbackRequest,
    db: Session = Depends(get_db)
):
    """
    Handle GitHub OAuth callback

    Flow:
    1. Frontend redirects to GitHub with client_id
    2. GitHub redirects back with code
    3. Frontend sends code to this endpoint
    4. Backend exchanges code for access token
    5. Backend fetches user info from GitHub
    6. Backend creates/updates user in database
    7. Backend returns JWT token
    """
    try:
        # Exchange code for GitHub access token
        github_token = await AuthService.exchange_code_for_token(callback_data.code)

        # Get user info from GitHub
        github_user = await AuthService.get_github_user(github_token)

        # Get client IP
        client_ip = request.client.host if request.client else None

        # Create or update user in database
        user = AuthService.get_or_create_user(db, github_user, client_ip)

        # Create JWT token
        access_token = AuthService.create_user_token(user)

        return TokenResponse(
            access_token=access_token,
            token_type="bearer",
            user=AdminUserResponse.model_validate(user)
        )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Authentication failed: {str(e)}"
        )


@router.get("/me", response_model=AdminUserResponse)
async def get_current_user_info(
    current_user: AdminUser = Depends(get_current_user)
):
    """Get current authenticated user information"""
    return AdminUserResponse.model_validate(current_user)


@router.get("/github/login-url")
def get_github_login_url():
    """Get GitHub OAuth login URL for frontend"""
    from ...core.config import settings

    # Frontend will use this URL to redirect to GitHub
    login_url = (
        f"https://github.com/login/oauth/authorize"
        f"?client_id={settings.GITHUB_CLIENT_ID}"
        f"&scope=read:user user:email"
    )

    return {"url": login_url}
