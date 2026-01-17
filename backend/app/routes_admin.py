"""
Admin Routes
These routes require authentication (login).
Only admin users can access these pages.
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file
from flask_login import login_required, login_user, logout_user, current_user
from app import db
from app.models import Product, ProductVariant, Enquiry, AdminUser
from app.services.csv_export import export_enquiries_to_csv
from app.config import Config

# Create admin blueprint
bp = Blueprint('admin', __name__)


@bp.route('/login', methods=['GET', 'POST'])
def login():
    """
    Admin login page
    GET: Shows login form
    POST: Authenticates user and creates session
    """
    if current_user.is_authenticated:
        # Already logged in, redirect to dashboard
        return redirect(url_for('admin.dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        # Find user by username
        user = AdminUser.query.filter_by(username=username).first()
        
        # Check if user exists and password is correct
        if user and user.check_password(password):
            # Login successful - Flask-Login handles session
            login_user(user)
            
            # Redirect to the page user was trying to access, or dashboard
            next_page = request.args.get('next')
            return redirect(next_page or url_for('admin.dashboard'))
        else:
            flash('Invalid username or password.', 'error')
    
    return render_template('admin/login.html')


@bp.route('/logout')
@login_required  # Decorator ensures user is logged in
def logout():
    """Logout route - clears session"""
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('admin.login'))


@bp.route('/dashboard')
@login_required
def dashboard():
    """
    Admin dashboard
    Shows statistics and overview
    """
    # Get counts for dashboard
    total_products = Product.query.count()
    available_products = Product.query.filter_by(availability=True).count()
    total_enquiries = Enquiry.query.count()
    new_enquiries = Enquiry.query.filter_by(status='new').count()
    
    # Get recent enquiries
    recent_enquiries = Enquiry.query.order_by(Enquiry.created_at.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html',
                         total_products=total_products,
                         available_products=available_products,
                         total_enquiries=total_enquiries,
                         new_enquiries=new_enquiries,
                         recent_enquiries=recent_enquiries)


# Product Management Routes
@bp.route('/products')
@login_required
def products_list():
    """List all products for admin"""
    products = Product.query.order_by(Product.name).all()
    return render_template('admin/products.html', products=products)


@bp.route('/products/new', methods=['GET', 'POST'])
@login_required
def product_new():
    """Create new product"""
    if request.method == 'POST':
        # Get form data
        name = request.form.get('name', '').strip()
        category = request.form.get('category', '').strip()
        description = request.form.get('description', '').strip()
        image_url = request.form.get('image_url', '').strip()
        availability = request.form.get('availability') == 'on'
        
        # Validation
        if not name or not category:
            flash('Name and category are required.', 'error')
            return render_template('admin/product_form.html', product=None)
        
        # Create product
        product = Product(
            name=name,
            category=category,
            description=description,
            image_url=image_url if image_url else None,
            availability=availability
        )
        
        db.session.add(product)
        db.session.commit()
        
        flash(f'Product "{name}" created successfully!', 'success')
        return redirect(url_for('admin.product_edit', product_id=product.id))
    
    return render_template('admin/product_form.html', product=None)


@bp.route('/products/<int:product_id>/edit', methods=['GET', 'POST'])
@login_required
def product_edit(product_id):
    """Edit existing product"""
    product = Product.query.get_or_404(product_id)
    
    if request.method == 'POST':
        # Update product fields
        product.name = request.form.get('name', '').strip()
        product.category = request.form.get('category', '').strip()
        product.description = request.form.get('description', '').strip()
        product.image_url = request.form.get('image_url', '').strip() or None
        product.availability = request.form.get('availability') == 'on'
        
        db.session.commit()
        flash('Product updated successfully!', 'success')
        return redirect(url_for('admin.products_list'))
    
    return render_template('admin/product_form.html', product=product)


@bp.route('/products/<int:product_id>/delete', methods=['POST'])
@login_required
def product_delete(product_id):
    """Delete product"""
    product = Product.query.get_or_404(product_id)
    
    product_name = product.name
    db.session.delete(product)
    db.session.commit()
    
    flash(f'Product "{product_name}" deleted successfully!', 'success')
    return redirect(url_for('admin.products_list'))


# Product Variant Management
@bp.route('/products/<int:product_id>/variants/add', methods=['POST'])
@login_required
def variant_add(product_id):
    """Add variant (size/price) to product"""
    product = Product.query.get_or_404(product_id)
    
    size_label = request.form.get('size_label', '').strip()
    price_str = request.form.get('price', '').strip()
    
    if not size_label or not price_str:
        flash('Size and price are required.', 'error')
        return redirect(url_for('admin.product_edit', product_id=product_id))
    
    try:
        # Convert price to paise (multiply by 100)
        price = int(float(price_str) * 100)
        
        variant = ProductVariant(
            product_id=product_id,
            size_label=size_label,
            price=price,
            is_active=True
        )
        
        db.session.add(variant)
        db.session.commit()
        
        flash(f'Variant "{size_label}" added successfully!', 'success')
    except ValueError:
        flash('Invalid price format.', 'error')
    
    return redirect(url_for('admin.product_edit', product_id=product_id))


@bp.route('/variants/<int:variant_id>/delete', methods=['POST'])
@login_required
def variant_delete(variant_id):
    """Delete variant"""
    variant = ProductVariant.query.get_or_404(variant_id)
    product_id = variant.product_id
    
    db.session.delete(variant)
    db.session.commit()
    
    flash('Variant deleted successfully!', 'success')
    return redirect(url_for('admin.product_edit', product_id=product_id))


@bp.route('/variants/<int:variant_id>/toggle', methods=['POST'])
@login_required
def variant_toggle(variant_id):
    """Toggle variant active status"""
    variant = ProductVariant.query.get_or_404(variant_id)
    variant.is_active = not variant.is_active
    
    db.session.commit()
    
    status = 'activated' if variant.is_active else 'deactivated'
    flash(f'Variant {status} successfully!', 'success')
    return redirect(url_for('admin.product_edit', product_id=variant.product_id))


# Enquiry Management Routes
@bp.route('/enquiries')
@login_required
def enquiries_list():
    """List all enquiries"""
    status_filter = request.args.get('status', '')
    
    query = Enquiry.query
    
    if status_filter:
        query = query.filter_by(status=status_filter)
    
    enquiries = query.order_by(Enquiry.created_at.desc()).all()
    
    return render_template('admin/enquiries.html', enquiries=enquiries, status_filter=status_filter)


@bp.route('/enquiries/<int:enquiry_id>/resolve', methods=['POST'])
@login_required
def enquiry_resolve(enquiry_id):
    """Mark enquiry as resolved"""
    enquiry = Enquiry.query.get_or_404(enquiry_id)
    enquiry.status = 'resolved'
    
    db.session.commit()
    
    flash('Enquiry marked as resolved!', 'success')
    return redirect(url_for('admin.enquiries_list'))


@bp.route('/enquiries/export')
@login_required
def enquiries_export():
    """Export enquiries to CSV"""
    enquiries = Enquiry.query.order_by(Enquiry.created_at.desc()).all()
    
    csv_output = export_enquiries_to_csv(enquiries)
    
    from io import BytesIO
    import csv
    
    # Convert StringIO to BytesIO for file download
    output = BytesIO()
    output.write(csv_output.getvalue().encode('utf-8'))
    output.seek(0)
    
    return send_file(
        output,
        mimetype='text/csv',
        as_attachment=True,
        download_name=f'enquiries_{db.session.query(Enquiry).count()}.csv'
    )


