"""
Database Models
These classes represent tables in the database using SQLAlchemy ORM.
ORM (Object-Relational Mapping) lets us work with databases using Python objects.
"""
from datetime import datetime
from app import db
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin


class Product(db.Model):
    """
    Product Model - Represents an oil product (e.g., Mustard Oil, Groundnut Oil)
    
    Attributes:
        id: Primary key
        name: Product name (e.g., "Cold-Pressed Mustard Oil")
        category: Product category (mustard, groundnut, sesame)
        description: Detailed product description
        availability: Whether product is in stock (True/False)
        image_url: URL to product image
        created_at, updated_at: Timestamps
    """
    __tablename__ = 'products'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # mustard, groundnut, sesame
    description = db.Column(db.Text)
    availability = db.Column(db.Boolean, default=True)
    image_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship: One product can have many variants (sizes)
    variants = db.relationship('ProductVariant', backref='product', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Product {self.name}>'
    
    def to_dict(self):
        """Convert product to dictionary (useful for JSON APIs)"""
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'description': self.description,
            'availability': self.availability,
            'image_url': self.image_url,
            'variants': [v.to_dict() for v in self.variants if v.is_active]
        }


class ProductVariant(db.Model):
    """
    Product Variant Model - Represents different sizes/prices for a product
    Example: Mustard Oil - 1L for ₹200, 5L for ₹900
    
    Attributes:
        id: Primary key
        product_id: Foreign key to Product
        size_label: Size description (e.g., "1L", "5L", "500ml")
        price: Price in rupees (stored as integer, e.g., 20000 = ₹200.00)
        is_active: Whether this variant is available
    """
    __tablename__ = 'product_variants'
    
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    size_label = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Integer, nullable=False)  # Price in paise (20000 = ₹200)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<ProductVariant {self.size_label} - ₹{self.price/100}>'
    
    def to_dict(self):
        """Convert variant to dictionary"""
        return {
            'id': self.id,
            'size_label': self.size_label,
            'price': self.price / 100,  # Convert paise to rupees
            'is_active': self.is_active
        }
    
    @property
    def price_rupees(self):
        """Helper property to get price in rupees"""
        return self.price / 100


class Enquiry(db.Model):
    """
    Enquiry Model - Stores customer enquiries/contact form submissions
    
    Attributes:
        id: Primary key
        name: Customer name
        phone: Customer phone number
        message: Enquiry message
        status: 'new' or 'resolved'
        created_at: Timestamp
    """
    __tablename__ = 'enquiries'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    message = db.Column(db.Text)
    status = db.Column(db.String(20), default='new')  # 'new' or 'resolved'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Enquiry from {self.name}>'
    
    def to_dict(self):
        """Convert enquiry to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'phone': self.phone,
            'message': self.message,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }


class AdminUser(db.Model, UserMixin):
    """
    Admin User Model - Stores admin login credentials
    Uses Flask-Login's UserMixin for authentication
    
    Attributes:
        id: Primary key
        username: Admin username
        password_hash: Hashed password (never store plain passwords!)
    """
    __tablename__ = 'admin_users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_password(self, password):
        """Hash and store password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify password against hash"""
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<AdminUser {self.username}>'


