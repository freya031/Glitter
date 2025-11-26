"""Database migration script to add admin tables"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.core.database import SessionLocal, engine, Base
from app.models.admin import AdminUser, AuditLog
from app.models.product import Product, Category

def migrate_database():
    """Create admin tables in existing database"""
    print("Running database migration for admin system...")

    try:
        # Import all models to ensure they're registered
        print("Importing models...")

        # Create all tables (will skip existing ones)
        print("Creating tables...")
        Base.metadata.create_all(bind=engine)

        print("✓ Migration complete!")
        print("\nNew tables created:")
        print("  - admin_users: Store admin user information from GitHub OAuth")
        print("  - audit_logs: Track all admin actions for security")

        print("\nNext steps:")
        print("1. Set up GitHub OAuth App at: https://github.com/settings/developers")
        print("2. Update .env file with GITHUB_CLIENT_ID and GITHUB_CLIENT_SECRET")
        print("3. First user to login will automatically become ADMIN")
        print("4. Additional users will be VIEWER by default")
        print("5. Admins can change user roles through the admin panel")

    except Exception as e:
        print(f"❌ Migration failed: {e}")
        raise


if __name__ == "__main__":
    migrate_database()
