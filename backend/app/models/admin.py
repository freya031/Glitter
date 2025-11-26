"""Admin user models for authentication and authorization"""
from sqlalchemy import Column, Integer, String, DateTime, Enum as SQLEnum
from sqlalchemy.sql import func
from ..core.database import Base
import enum


class UserRole(str, enum.Enum):
    """User role enumeration for RBAC"""
    ADMIN = "admin"  # Full access
    EDITOR = "editor"  # Can create/edit products
    VIEWER = "viewer"  # Read-only access


class AdminUser(Base):
    """Admin user model for GitHub OAuth authentication"""
    __tablename__ = "admin_users"

    id = Column(Integer, primary_key=True, index=True)
    github_id = Column(String(100), unique=True, nullable=False, index=True)
    username = Column(String(100), nullable=False)
    email = Column(String(200), unique=True, nullable=True)
    avatar_url = Column(String(500), nullable=True)
    role = Column(SQLEnum(UserRole), default=UserRole.VIEWER, nullable=False)
    is_active = Column(Integer, default=1)  # 0 or 1 for SQLite boolean
    last_login = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self):
        return f"<AdminUser {self.username} ({self.role})>"


class AuditLog(Base):
    """Audit log for tracking admin actions"""
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    action = Column(String(50), nullable=False)  # CREATE, UPDATE, DELETE
    resource_type = Column(String(50), nullable=False)  # product, category, etc.
    resource_id = Column(Integer, nullable=True)
    details = Column(String(1000), nullable=True)  # JSON string
    ip_address = Column(String(45), nullable=True)
    user_agent = Column(String(500), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return f"<AuditLog {self.action} {self.resource_type}:{self.resource_id}>"
