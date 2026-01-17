"""
Flask Application Factory Pattern
This is the main entry point that creates and configures the Flask app.
Using the factory pattern allows for better testing and configuration management.
"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from app.config import Config

# Initialize extensions (but don't bind to app yet)
# This allows us to create the app first, then bind extensions
db = SQLAlchemy()
login_manager = LoginManager()

def create_app(config_class=Config):
    """
    Application Factory Function
    Creates and configures the Flask application instance.
    
    Args:
        config_class: Configuration class to use (default: Config)
    
    Returns:
        Flask application instance
    """
    # Create Flask app instance
    # Specify template and static folders explicitly
    app = Flask(__name__, 
                template_folder='templates',
                static_folder='static')
    
    # Load configuration from config class
    app.config.from_object(config_class)
    
    # Initialize extensions with the app
    db.init_app(app)
    login_manager.init_app(app)
    
    # Configure Flask-Login
    login_manager.login_view = 'admin.login'  # Redirect to login if not authenticated
    login_manager.login_message = 'Please log in to access the admin panel.'
    login_manager.login_message_category = 'info'
    
    # Import models here to avoid circular imports
    # Models need db to be initialized first
    from app.models import AdminUser
    
    @login_manager.user_loader
    def load_user(user_id):
        """Flask-Login callback to load user from session"""
        return AdminUser.query.get(int(user_id))
    
    # Register blueprints (route groups)
    from app.routes_public import bp as public_bp
    app.register_blueprint(public_bp)
    
    from app.routes_admin import bp as admin_bp
    app.register_blueprint(admin_bp, url_prefix='/admin')
    
    # Create database tables on first run
    with app.app_context():
        db.create_all()
        
        # Create default admin user if it doesn't exist
        from app.services.auth import create_default_admin
        create_default_admin()
    
    return app

