# Learning Guide: Understanding the Oil Business Website

This document explains each component of the project step-by-step to help you learn Flask development.

---

## 📚 Table of Contents

1. [Project Architecture Overview](#project-architecture-overview)
2. [Step-by-Step Implementation Explanation](#step-by-step-implementation-explanation)
3. [Key Concepts Explained](#key-concepts-explained)
4. [How Each Component Works](#how-each-component-works)

---

## 🏗️ Project Architecture Overview

### What is a Flask Application?

Flask is a **micro web framework** for Python. It helps you build web applications quickly.

**Key Components:**
- **Routes**: URLs that users visit (e.g., `/products`, `/admin/login`)
- **Templates**: HTML files that display content
- **Models**: Database tables represented as Python classes
- **Services**: Business logic (e.g., generating WhatsApp links)

### Application Flow

```
User Browser → Nginx (Web Server) → Gunicorn (WSGI Server) → Flask App → Database
```

---

## 📖 Step-by-Step Implementation Explanation

### Step 1: Configuration (`config.py`)

**What it does:**
- Stores all settings in one place
- Loads values from environment variables (`.env` file)
- Keeps secrets secure (not hardcoded)

**Key Concepts:**
- **Environment Variables**: Settings that change between development/production
- **Secret Key**: Used to encrypt session data (must be secret!)

**Example:**
```python
SECRET_KEY = os.environ.get('SECRET_KEY') or 'default-key'
```
This means: "Get SECRET_KEY from environment, or use 'default-key' if not found"

---

### Step 2: Flask App Factory (`__init__.py`)

**What is an App Factory?**
Instead of creating the app directly, we use a **factory function** that creates and configures the app.

**Why?**
- Better for testing (can create multiple app instances)
- Easier configuration management
- Cleaner code organization

**What happens:**
1. Create Flask app instance
2. Load configuration
3. Initialize database (SQLAlchemy)
4. Setup authentication (Flask-Login)
5. Register routes (blueprints)
6. Create database tables
7. Create default admin user

**Key Code:**
```python
def create_app(config_class=Config):
    app = Flask(__name__)
    db.init_app(app)  # Connect database to app
    # ... more setup
    return app
```

---

### Step 3: Database Models (`models.py`)

**What are Models?**
Models are Python classes that represent database tables. SQLAlchemy (ORM) converts Python objects to SQL queries.

**Example Model:**
```python
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
```

**What this means:**
- `Product` = Table name in database
- `id` = Column (auto-incrementing number)
- `name` = Column (text, max 200 characters, required)

**Relationships:**
```python
variants = db.relationship('ProductVariant', backref='product')
```
This means: "One Product can have many ProductVariants"

**Password Security:**
```python
def set_password(self, password):
    self.password_hash = generate_password_hash(password)
```
We **never store plain passwords!** Always hash them using `werkzeug.security`.

---

### Step 4: Routes - Public Pages (`routes_public.py`)

**What are Routes?**
Routes are URL patterns that map to Python functions. When a user visits a URL, Flask calls the corresponding function.

**Example:**
```python
@bp.route('/products')
def products():
    products = Product.query.all()
    return render_template('products.html', products=products)
```

**What happens:**
1. User visits `/products`
2. Flask calls `products()` function
3. Function queries database for all products
4. Function renders `products.html` template with data
5. HTML is sent to user's browser

**HTTP Methods:**
- `GET`: Retrieve data (view page)
- `POST`: Submit data (form submission)

**Example POST route:**
```python
@bp.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Process form data
        name = request.form.get('name')
        # Save to database
    return render_template('contact.html')
```

---

### Step 5: Routes - Admin Panel (`routes_admin.py`)

**Authentication Decorator:**
```python
@login_required
def dashboard():
    # Only logged-in users can access this
```

**What `@login_required` does:**
- Checks if user is logged in
- If not, redirects to login page
- If yes, allows access

**Flask-Login:**
- Manages user sessions
- Provides `current_user` object
- Handles login/logout

**CRUD Operations:**
- **Create**: `product_new()` - Add new product
- **Read**: `products_list()` - View all products
- **Update**: `product_edit()` - Modify product
- **Delete**: `product_delete()` - Remove product

---

### Step 6: Services (Business Logic)

**Why separate services?**
- Keeps routes clean
- Reusable code
- Easier to test

**WhatsApp Service (`whatsapp.py`):**
```python
def make_whatsapp_link(product_name, size_label, price):
    message = f"Hi, I want to order: {product_name}"
    encoded = quote(message)  # URL encode
    return f"https://wa.me/{phone}?text={encoded}"
```

**What URL encoding does:**
- Converts special characters to `%XX` format
- Example: "Hello World" → "Hello%20World"

**Auth Service (`auth.py`):**
- Creates default admin user on first run
- Ensures there's always an admin to login

**CSV Export (`csv_export.py`):**
- Converts database records to CSV format
- Uses Python's `csv` module
- Returns file for download

---

### Step 7: Templates (HTML with Jinja2)

**What is Jinja2?**
Template engine that lets you insert Python variables into HTML.

**Base Template (`base.html`):**
- Common layout for all pages
- Navigation bar, footer
- Other templates extend this

**Template Inheritance:**
```html
{% extends "base.html" %}
{% block content %}
    <!-- Page-specific content -->
{% endblock %}
```

**Template Variables:**
```html
<h1>{{ business_name }}</h1>
```

**Template Logic:**
```html
{% if product.availability %}
    <span>In Stock</span>
{% else %}
    <span>Out of Stock</span>
{% endif %}
```

**Loops:**
```html
{% for product in products %}
    <div>{{ product.name }}</div>
{% endfor %}
```

---

### Step 8: Static Files (CSS/JS)

**CSS (`style.css`):**
- Custom styling
- Complements Bootstrap
- Responsive design rules

**JavaScript (`main.js`):**
- Auto-dismiss alerts
- Form validation
- Interactive features

**How Flask serves static files:**
- Files in `static/` folder
- Accessible at `/static/css/style.css`
- Nginx serves these directly in production (faster)

---

### Step 9: Blueprints

**What are Blueprints?**
Way to organize routes into groups. Like modules for your app.

**Why use them?**
- Better code organization
- Can register with URL prefix
- Easier to manage large apps

**Example:**
```python
bp = Blueprint('admin', __name__)
app.register_blueprint(bp, url_prefix='/admin')
```
All routes in this blueprint start with `/admin`

---

### Step 10: Database Operations

**Querying:**
```python
# Get all products
products = Product.query.all()

# Filter
products = Product.query.filter_by(category='mustard').all()

# Get one
product = Product.query.get(1)  # Get product with id=1
```

**Creating:**
```python
product = Product(name="Mustard Oil", category="mustard")
db.session.add(product)
db.session.commit()  # Save to database
```

**Updating:**
```python
product.name = "New Name"
db.session.commit()
```

**Deleting:**
```python
db.session.delete(product)
db.session.commit()
```

---

## 🔑 Key Concepts Explained

### 1. **Request-Response Cycle**

```
1. User clicks link → Browser sends HTTP request
2. Request reaches Flask app
3. Flask matches URL to route function
4. Function processes request (query DB, etc.)
5. Function returns HTML (response)
6. Browser displays HTML
```

### 2. **Session Management**

- Flask-Login stores user ID in encrypted cookie
- Cookie sent with each request
- Flask-Login loads user from database using ID
- Provides `current_user` object

### 3. **Database Relationships**

**One-to-Many:**
- One Product → Many ProductVariants
- Example: Mustard Oil → 1L, 5L, 10L

**Foreign Key:**
```python
product_id = db.Column(db.Integer, db.ForeignKey('products.id'))
```
Links ProductVariant to Product

### 4. **Security Best Practices**

1. **Password Hashing**: Never store plain passwords
2. **Secret Key**: Must be random and secret
3. **SQL Injection Prevention**: SQLAlchemy handles this
4. **CSRF Protection**: Flask-WTF can add this (optional)
5. **HTTPS**: Always use in production

### 5. **Environment Variables**

**Why?**
- Different settings for dev/production
- Keep secrets out of code
- Easy to change without editing code

**Example:**
```bash
# .env file (not committed to git)
SECRET_KEY=super-secret-key
DATABASE_URL=sqlite:///oil.db
```

---

## 🛠️ How Each Component Works

### Home Page Flow

1. User visits `/`
2. `home()` function called
3. Queries database for featured products
4. Renders `home.html` with products
5. Browser displays page

### Product Ordering Flow

1. User clicks "Order on WhatsApp" on product page
2. JavaScript or template generates WhatsApp URL
3. URL includes product name, size, price
4. Opens WhatsApp with pre-filled message
5. User sends message to business

### Admin Login Flow

1. User visits `/admin/login`
2. Enters username/password
3. Flask-Login checks credentials
4. If correct, creates session cookie
5. Redirects to dashboard
6. Future requests include cookie
7. Flask-Login loads user from cookie

### Enquiry Submission Flow

1. User fills contact form
2. Submits form (POST request)
3. Route validates data
4. Creates Enquiry record in database
5. Shows success message
6. Admin can view in admin panel

---

## 🚀 Next Steps to Learn

1. **Add Features:**
   - Image upload for products
   - Email notifications for enquiries
   - Product search functionality

2. **Improve Security:**
   - Add CSRF protection
   - Rate limiting
   - Input sanitization

3. **Enhance UI:**
   - Add animations
   - Improve mobile experience
   - Add product image gallery

4. **Database:**
   - Migrate to PostgreSQL
   - Add database migrations (Alembic)
   - Add indexes for performance

5. **Testing:**
   - Write unit tests
   - Write integration tests
   - Test admin functions

---

## 📝 Common Patterns You'll See

### Pattern 1: Form Handling
```python
if request.method == 'POST':
    # Process form
    data = request.form.get('field')
    # Validate
    # Save to database
    return redirect(url_for('success'))
return render_template('form.html')  # Show form
```

### Pattern 2: Error Handling
```python
product = Product.query.get_or_404(product_id)
# If product not found, returns 404 page automatically
```

### Pattern 3: Flash Messages
```python
flash('Success message', 'success')
# Displays message on next page load
```

### Pattern 4: Template Filters
```html
{{ product.name|title }}  <!-- Capitalizes first letter -->
{{ product.price|currency }}  <!-- Formats as currency -->
```

---

## 🎓 Learning Resources

- **Flask Documentation**: https://flask.palletsprojects.com/
- **SQLAlchemy Docs**: https://docs.sqlalchemy.org/
- **Jinja2 Templates**: https://jinja.palletsprojects.com/
- **Bootstrap 5**: https://getbootstrap.com/

---

## 💡 Tips for Learning

1. **Read the code**: Understand what each line does
2. **Modify and test**: Change code, see what happens
3. **Add features**: Practice by adding new functionality
4. **Debug**: When something breaks, read error messages
5. **Use print()**: Add print statements to see what's happening

---

**Happy Learning!** 🎉

