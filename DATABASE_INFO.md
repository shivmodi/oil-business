# Database Information

## 📍 Where is Your Database?

**Location:**
```
/home/shiv-kumar-modi/Downloads/myflaskapp/oil_business/backend/oil_business.db
```

**Current Status:**
- ✅ Database file exists (24 KB)
- ✅ Created automatically on first app run
- ✅ Contains all your data (products, enquiries, admin users)

---

## 🔍 View Your Database

### Method 1: Using SQLite Command Line

```bash
# Navigate to backend folder
cd /home/shiv-kumar-modi/Downloads/myflaskapp/oil_business/backend

# Open database
sqlite3 oil_business.db

# View all tables
.tables

# View products
SELECT * FROM products;

# View enquiries
SELECT * FROM enquiries;

# View admin users (usernames only, passwords are hashed)
SELECT id, username, created_at FROM admin_users;

# Exit
.quit
```

### Method 2: Using Python

```python
from app import create_app, db
from app.models import Product, Enquiry, AdminUser

app = create_app()
with app.app_context():
    # View all products
    products = Product.query.all()
    for p in products:
        print(f"{p.id}: {p.name} - {p.category}")
    
    # View all enquiries
    enquiries = Enquiry.query.all()
    for e in enquiries:
        print(f"{e.name} - {e.phone} - {e.status}")
```

### Method 3: Check File Size

```bash
ls -lh backend/oil_business.db
# Shows: -rw-r--r-- 1 user user 24K Jan 17 13:18 oil_business.db
```

---

## 📊 Database Structure

### Tables in Your Database

1. **products**
   - id, name, category, description
   - availability, image_url
   - created_at, updated_at

2. **product_variants**
   - id, product_id (foreign key)
   - size_label, price, is_active
   - created_at

3. **enquiries**
   - id, name, phone, message
   - status, created_at

4. **admin_users**
   - id, username, password_hash
   - created_at

---

## 🔄 How Database is Created

**When you run `python run.py`:**

```python
# backend/app/__init__.py
def create_app():
    # ...
    with app.app_context():
        db.create_all()  # Creates database file and tables
        create_default_admin()  # Creates admin user
```

**What happens:**
1. Flask checks if `oil_business.db` exists
2. If not → creates new file
3. Creates all tables (products, variants, enquiries, admin_users)
4. Creates default admin user (username: admin)

---

## 💾 Database File Details

**File Type:** SQLite Database
**Format:** Binary (not human-readable)
**Location:** `backend/oil_business.db`
**Size:** Grows as you add data

**What's stored:**
- All product information
- All product variants (sizes/prices)
- All customer enquiries
- Admin user credentials (hashed passwords)

---

## 🚀 Production: Database Migration

### Current Setup (Development)
- ✅ SQLite file: `oil_business.db`
- ✅ Created automatically
- ✅ Works for development

### Production Setup (Recommended)

**Option 1: Keep SQLite (Simple)**
- Copy `oil_business.db` to production server
- Works for small sites (< 1000 daily visitors)

**Option 2: PostgreSQL (Recommended)**
- Better for production
- Handles concurrent users
- More reliable

**Migration Steps:**

1. **Install PostgreSQL on server:**
```bash
sudo apt install postgresql postgresql-contrib
```

2. **Create database:**
```sql
CREATE DATABASE oil_business;
CREATE USER oiluser WITH PASSWORD 'secure_password';
GRANT ALL PRIVILEGES ON DATABASE oil_business TO oiluser;
```

3. **Update .env file:**
```bash
# Change from:
DATABASE_URL=sqlite:///oil_business.db

# To:
DATABASE_URL=postgresql://oiluser:secure_password@localhost/oil_business
```

4. **Export SQLite data (optional):**
```bash
sqlite3 oil_business.db .dump > backup.sql
```

5. **Import to PostgreSQL:**
```bash
psql oil_business < backup.sql
```

6. **Update code (if needed):**
- SQLAlchemy works with both SQLite and PostgreSQL
- No code changes needed!

---

## 🔐 Backup Your Database

### SQLite Backup

**Simple copy:**
```bash
cp backend/oil_business.db backend/oil_business_backup_$(date +%Y%m%d).db
```

**SQLite backup command:**
```bash
sqlite3 backend/oil_business.db ".backup backup.db"
```

**Automated backup script:**
```bash
#!/bin/bash
# backup_db.sh
BACKUP_DIR="/path/to/backups"
DB_FILE="/path/to/oil_business.db"
DATE=$(date +%Y%m%d_%H%M%S)

cp "$DB_FILE" "$BACKUP_DIR/oil_business_$DATE.db"
echo "Backup created: oil_business_$DATE.db"
```

**Schedule with cron:**
```bash
# Run daily at 2 AM
0 2 * * * /path/to/backup_db.sh
```

---

## 🛠️ Database Maintenance

### Check Database Integrity

```bash
sqlite3 oil_business.db "PRAGMA integrity_check;"
```

### Optimize Database

```bash
sqlite3 oil_business.db "VACUUM;"
```

### View Database Size

```bash
du -h backend/oil_business.db
```

### Count Records

```python
from app import create_app, db
from app.models import Product, Enquiry

app = create_app()
with app.app_context():
    print(f"Products: {Product.query.count()}")
    print(f"Enquiries: {Enquiry.query.count()}")
```

---

## ❓ Common Questions

**Q: Can I edit the database directly?**
A: Yes, but be careful! Use SQLite tools or admin panel.

**Q: What if I delete the database file?**
A: It will be recreated on next run, but you'll lose all data!

**Q: Can I use MySQL instead?**
A: Yes! Change `DATABASE_URL` to:
   ```
   mysql+pymysql://user:password@localhost/oil_business
   ```

**Q: How do I reset the database?**
A: Delete `oil_business.db` and restart the app.

**Q: Where is the database in production?**
A: Same location on server, or PostgreSQL if migrated.

---

## 📝 Summary

- **Location:** `backend/oil_business.db`
- **Created:** Automatically on first run
- **Contains:** Products, variants, enquiries, admin users
- **Backup:** Copy the file regularly
- **Production:** Consider PostgreSQL for better performance

**Your database is working! Check it with:**
```bash
sqlite3 backend/oil_business.db ".tables"
```


