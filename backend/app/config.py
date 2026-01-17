"""
Configuration file for the Flask application.
This loads settings from environment variables for security.
"""
import os
from pathlib import Path

# Get the base directory (backend folder)
basedir = Path(__file__).parent.parent

class Config:
    """Base configuration class"""
    # Secret key for Flask sessions - MUST be changed in production
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Database configuration
    # SQLite for development, can be changed to MySQL/PostgreSQL later
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        f'sqlite:///{basedir / "oil_business.db"}'
    
    # Disable SQLAlchemy event system to save resources
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Admin credentials (default, should be changed via env)
    ADMIN_DEFAULT_USER = os.environ.get('ADMIN_DEFAULT_USER') or 'admin'
    ADMIN_DEFAULT_PASS = os.environ.get('ADMIN_DEFAULT_PASS') or 'admin123'
    
    # Business information
    BUSINESS_NAME = os.environ.get('BUSINESS_NAME') or 'Karni Oil'
    BUSINESS_WHATSAPP_NUMBER = os.environ.get('BUSINESS_WHATSAPP_NUMBER') or '917800000000'
    BUSINESS_ADDRESS = os.environ.get('BUSINESS_ADDRESS') or 'Sundar Floor Mill, Behind Bus Stand, Nokha'
    BUSINESS_PHONE = os.environ.get('BUSINESS_PHONE') or '+91-XXXXXXXXXX'

