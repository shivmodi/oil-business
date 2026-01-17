# Oil Business Website

A complete Flask-based website for an oil business with public pages, admin panel, and WhatsApp ordering integration.

## Features

### Public Features
- **Home Page**: Hero section, USPs, featured products
- **Products Catalog**: Browse all products with category filters
- **Product Details**: View product information, sizes, prices, and order via WhatsApp
- **About Page**: Business story and quality information
- **Contact/Enquiry Form**: Customers can submit enquiries

### Admin Features
- **Secure Login**: Admin authentication with Flask-Login
- **Dashboard**: Overview of products and enquiries
- **Product Management**: Create, edit, delete products
- **Variant Management**: Add multiple sizes/prices per product
- **Enquiry Management**: View, resolve, and export enquiries to CSV

### Technical Features
- SQLite database (easily upgradeable to MySQL/PostgreSQL)
- WhatsApp ordering links for each product variant
- Responsive Bootstrap 5 design
- Production-ready deployment setup

## Project Structure

```
oil_business/
├── backend/
│   ├── app/
│   │   ├── __init__.py          # Flask app factory
│   │   ├── config.py            # Configuration
│   │   ├── models.py            # Database models
│   │   ├── routes_public.py     # Public routes
│   │   ├── routes_admin.py      # Admin routes
│   │   ├── services/            # Business logic
│   │   │   ├── whatsapp.py      # WhatsApp link generator
│   │   ├── ├── auth.py          # Authentication helpers
│   │   │   └── csv_export.py    # CSV export service
│   │   ├── templates/           # Jinja2 templates
│   │   │   ├── base.html
│   │   │   ├── home.html
│   │   │   ├── products.html
│   │   │   ├── product_detail.html
│   │   │   ├── about.html
│   │   │   ├── contact.html
│   │   │   └── admin/
│   │   │       ├── base.html
│   │   │       ├── login.html
│   │   │       ├── dashboard.html
│   │   │       ├── products.html
│   │   │       ├── product_form.html
│   │   │       └── enquiries.html
│   │   └── static/
│   │       ├── css/style.css
│   │       └── js/main.js
│   ├── run.py                   # Development server entry point
│   └── requirements.txt         # Python dependencies
├── deployment/                  # Deployment configurations
│   ├── nginx.conf              # Nginx configuration
│   ├── gunicorn.service        # Systemd service file
│   └── deploy_steps.md         # Deployment guide
└── README.md                   # This file
```

## Setup Instructions

### 1. Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### 2. Clone/Download the Project
```bash
cd /path/to/oil_business
```

### 3. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 4. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 5. Configure Environment Variables
Create a `.env` file in the `backend` directory (or set environment variables):

```bash
# Copy from .env.example or create manually
SECRET_KEY=your-super-secret-key-here
DATABASE_URL=sqlite:///oil_business.db
ADMIN_DEFAULT_USER=admin
ADMIN_DEFAULT_PASS=change-this-password
BUSINESS_NAME=Karni Oil
BUSINESS_WHATSAPP_NUMBER=917800000000
BUSINESS_ADDRESS=Sundar Floor Mill, Behind Bus Stand, Nokha
BUSINESS_PHONE=+91-XXXXXXXXXX
```

### 6. Run the Application

#### Development Mode
```bash
python run.py
```

The application will be available at `http://localhost:5000`

#### Access Points
- **Public Site**: http://localhost:5000/
- **Admin Panel**: http://localhost:5000/admin/login
  - Default username: `admin`
  - Default password: `admin123` (change this in production!)

## Database

The application uses SQLite by default. The database file (`oil_business.db`) will be created automatically on first run.

### Database Models
- **Product**: Main product information
- **ProductVariant**: Different sizes/prices for products
- **Enquiry**: Customer enquiries
- **AdminUser**: Admin login credentials

## Deployment

See `deployment/deploy_steps.md` for detailed production deployment instructions on Ubuntu VPS with Nginx and Gunicorn.

### Quick Production Setup
1. Install dependencies
2. Set environment variables
3. Run with Gunicorn: `gunicorn -w 4 -b 0.0.0.0:5000 run:app`
4. Configure Nginx as reverse proxy
5. Setup SSL with Let's Encrypt

## Security Notes

⚠️ **IMPORTANT FOR PRODUCTION:**
1. Change `SECRET_KEY` in `.env`
2. Change default admin password
3. Use strong passwords
4. Enable HTTPS (SSL)
5. Keep dependencies updated
6. Consider using PostgreSQL/MySQL instead of SQLite for production

## WhatsApp Integration

The website generates WhatsApp links for ordering. Format:
```
https://wa.me/<PHONE>?text=<ENCODED_MESSAGE>
```

Set `BUSINESS_WHATSAPP_NUMBER` in your `.env` file (format: country code + number, e.g., 917800000000 for India).

## Customization

### Adding Products
1. Login to admin panel
2. Go to Products → Add New Product
3. Fill in product details
4. Add variants (sizes and prices)

### Changing Business Information
Update environment variables:
- `BUSINESS_NAME`
- `BUSINESS_ADDRESS`
- `BUSINESS_PHONE`
- `BUSINESS_WHATSAPP_NUMBER`

### Styling
Edit `backend/app/static/css/style.css` for custom styling.

## Troubleshooting

### Database Issues
- Delete `oil_business.db` to reset database
- Check database file permissions

### Import Errors
- Ensure virtual environment is activated
- Verify all dependencies are installed: `pip install -r requirements.txt`

### Port Already in Use
- Change port in `run.py`: `app.run(port=5001)`
- Or kill process using port 5000

## License

This project is provided as-is for educational and commercial use.

## Support

For issues or questions, please check the deployment guide or create an issue in the repository.

