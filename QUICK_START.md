# Quick Start Guide

Get your Oil Business website running in 5 minutes!

## Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

## Step 1: Navigate to Project

```bash
cd /home/shiv-kumar-modi/Downloads/myflaskapp/oil_business/backend
```

## Step 2: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Create .env File (Optional)

Create a `.env` file in the `backend` directory:

```bash
nano .env
```

Add these lines (or leave defaults):
```
SECRET_KEY=dev-secret-key-change-in-production
DATABASE_URL=sqlite:///oil_business.db
ADMIN_DEFAULT_USER=admin
ADMIN_DEFAULT_PASS=admin123
BUSINESS_NAME=Karni Oil
BUSINESS_WHATSAPP_NUMBER=917800000000
BUSINESS_ADDRESS=Sundar Floor Mill, Behind Bus Stand, Nokha
BUSINESS_PHONE=+91-XXXXXXXXXX
```

Save and exit (Ctrl+X, Y, Enter)

## Step 5: Run the Application

```bash
python run.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
```

## Step 6: Access the Website

Open your browser and visit:
- **Public Site**: http://localhost:5000
- **Admin Panel**: http://localhost:5000/admin/login
  - Username: `admin`
  - Password: `admin123`

## What's Next?

1. **Add Products**: Login to admin panel → Products → Add New Product
2. **Add Variants**: Edit a product → Add sizes and prices
3. **Test WhatsApp**: Click "Order on WhatsApp" on any product
4. **Submit Enquiry**: Fill contact form and check admin panel

## Troubleshooting

### Port Already in Use
Change port in `run.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Module Not Found
Make sure virtual environment is activated:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Database Errors
Delete `oil_business.db` and restart the app (it will recreate).

## Ready for Production?

See `deployment/deploy_steps.md` for production deployment guide.

---

**That's it! Your website is running!** 🎉

