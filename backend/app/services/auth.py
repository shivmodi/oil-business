"""
Authentication Service
Handles admin user creation and authentication logic.
"""
from app import db
from app.models import AdminUser
from app.config import Config


def create_default_admin():
    """
    Create default admin user if it doesn't exist.
    This runs on app startup to ensure there's always an admin user.
    """
    # Check if admin user already exists
    admin = AdminUser.query.filter_by(username=Config.ADMIN_DEFAULT_USER).first()
    
    if not admin:
        # Create new admin user
        admin = AdminUser(username=Config.ADMIN_DEFAULT_USER)
        admin.set_password(Config.ADMIN_DEFAULT_PASS)
        
        db.session.add(admin)
        db.session.commit()
        
        print(f"Created default admin user: {Config.ADMIN_DEFAULT_USER}")
    else:
        print(f"Admin user already exists: {Config.ADMIN_DEFAULT_USER}")


