"""
Public Routes
These routes are accessible to everyone (customers).
No authentication required.
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app import db
from app.models import Product, Enquiry
from app.config import Config

# Create a Blueprint - groups related routes together
bp = Blueprint('public', __name__)


@bp.route('/')
def home():
    """
    Home page route
    Displays hero section, USPs, and call-to-action buttons
    """
    # Get a few featured products for the home page
    featured_products = Product.query.filter_by(availability=True).limit(3).all()
    
    return render_template('home.html', 
                         featured_products=featured_products,
                         business_name=Config.BUSINESS_NAME)


@bp.route('/products')
def products():
    """
    Products listing page
    Shows all products with optional category filter
    """
    # Get filter parameters from URL query string
    category = request.args.get('category', '')
    available_only = request.args.get('available', 'false').lower() == 'true'
    
    # Start with base query
    query = Product.query
    
    # Apply filters
    if category:
        query = query.filter_by(category=category)
    
    if available_only:
        query = query.filter_by(availability=True)
    
    # Get all products matching filters
    products = query.order_by(Product.name).all()
    
    # Get unique categories for filter dropdown
    categories = db.session.query(Product.category).distinct().all()
    categories = [cat[0] for cat in categories]
    
    return render_template('products.html', 
                         products=products,
                         categories=categories,
                         current_category=category,
                         available_only=available_only)


@bp.route('/products/<int:product_id>')
def product_detail(product_id):
    """
    Product detail page
    Shows full product information and all available sizes/variants
    """
    from app.services.whatsapp import make_whatsapp_link_from_variant
    
    product = Product.query.get_or_404(product_id)
    
    # Get active variants (sizes) for this product
    variants = [v for v in product.variants if v.is_active]
    
    # Generate WhatsApp links for each variant
    variant_data = []
    for variant in variants:
        variant_data.append({
            'variant': variant,
            'whatsapp_link': make_whatsapp_link_from_variant(product, variant)
        })
    
    return render_template('product_detail.html', 
                         product=product,
                         variant_data=variant_data)


@bp.route('/about')
def about():
    """
    About page
    Shows business story, mill details, quality information
    """
    return render_template('about.html', business_name=Config.BUSINESS_NAME)


@bp.route('/contact', methods=['GET', 'POST'])
def contact():
    """
    Contact page with enquiry form
    GET: Shows contact form
    POST: Processes form submission and saves enquiry to database
    """
    if request.method == 'POST':
        # Get form data
        name = request.form.get('name', '').strip()
        phone = request.form.get('phone', '').strip()
        message = request.form.get('message', '').strip()
        
        # Basic validation
        if not name or not phone:
            flash('Name and phone are required.', 'error')
            return render_template('contact.html')
        
        # Validate phone length (basic check)
        if len(phone) < 10:
            flash('Please enter a valid phone number.', 'error')
            return render_template('contact.html')
        
        # Create new enquiry
        enquiry = Enquiry(
            name=name,
            phone=phone,
            message=message,
            status='new'
        )
        
        # Save to database
        db.session.add(enquiry)
        db.session.commit()
        
        # Show success message
        flash('Thank you! We will contact you soon.', 'success')
        return redirect(url_for('public.contact'))
    
    # GET request - show form
    return render_template('contact.html',
                         business_name=Config.BUSINESS_NAME,
                         business_address=Config.BUSINESS_ADDRESS,
                         business_phone=Config.BUSINESS_PHONE,
                         whatsapp_number=Config.BUSINESS_WHATSAPP_NUMBER)


# API Routes (optional, for future frontend separation)
@bp.route('/api/products')
def api_products():
    """API endpoint to get products as JSON"""
    category = request.args.get('category', '')
    available_only = request.args.get('available', 'false').lower() == 'true'
    
    query = Product.query
    
    if category:
        query = query.filter_by(category=category)
    
    if available_only:
        query = query.filter_by(availability=True)
    
    products = query.all()
    
    return jsonify([p.to_dict() for p in products])


@bp.route('/api/products/<int:product_id>')
def api_product_detail(product_id):
    """API endpoint to get single product as JSON"""
    product = Product.query.get_or_404(product_id)
    return jsonify(product.to_dict())


@bp.route('/api/enquiries', methods=['POST'])
def api_enquiries():
    """API endpoint to create enquiry"""
    data = request.get_json()
    
    if not data or not data.get('name') or not data.get('phone'):
        return jsonify({'error': 'Name and phone are required'}), 400
    
    enquiry = Enquiry(
        name=data['name'],
        phone=data['phone'],
        message=data.get('message', ''),
        status='new'
    )
    
    db.session.add(enquiry)
    db.session.commit()
    
    return jsonify({'message': 'Enquiry submitted successfully'}), 201

