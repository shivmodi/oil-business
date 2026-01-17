# Production Deployment Guide

Complete step-by-step guide to deploy the Oil Business website on Ubuntu VPS (DigitalOcean, AWS, etc.)

## Prerequisites

- Ubuntu 20.04/22.04 VPS
- Domain name pointed to your server's IP
- SSH access to the server
- Basic knowledge of Linux commands

---

## Step 1: Initial Server Setup

### 1.1 Update System
```bash
sudo apt update
sudo apt upgrade -y
```

### 1.2 Install Required Packages
```bash
sudo apt install -y python3 python3-pip python3-venv nginx git
```

### 1.3 Create User (Optional, for security)
```bash
sudo adduser oilbusiness
sudo usermod -aG sudo oilbusiness
su - oilbusiness
```

---

## Step 2: Clone/Upload Project

### Option A: Clone from Git
```bash
cd ~
git clone <your-repo-url> oil_business
cd oil_business
```

### Option B: Upload via SCP
```bash
# From your local machine:
scp -r /path/to/oil_business youruser@your-server-ip:~/
```

### Option C: Manual Upload
Use SFTP client (FileZilla, WinSCP) to upload project files.

---

## Step 3: Setup Python Environment

```bash
cd ~/oil_business/backend
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

## Step 4: Configure Environment Variables

```bash
cd ~/oil_business/backend
nano .env
```

Add the following (adjust values):
```bash
SECRET_KEY=your-super-secret-key-generate-with-openssl-rand-hex-32
DATABASE_URL=sqlite:///oil_business.db
ADMIN_DEFAULT_USER=admin
ADMIN_DEFAULT_PASS=your-strong-password-here
BUSINESS_NAME=Karni Oil
BUSINESS_WHATSAPP_NUMBER=917800000000
BUSINESS_ADDRESS=Sundar Floor Mill, Behind Bus Stand, Nokha
BUSINESS_PHONE=+91-XXXXXXXXXX
```

Generate a secure SECRET_KEY:
```bash
openssl rand -hex 32
```

Save and exit (Ctrl+X, Y, Enter)

---

## Step 5: Initialize Database

```bash
cd ~/oil_business/backend
source venv/bin/activate
python3 -c "from app import create_app; from app.config import Config; app = create_app(Config); print('Database initialized!')"
```

This creates the database and default admin user.

---

## Step 6: Test Application Locally

```bash
cd ~/oil_business/backend
source venv/bin/activate
python3 run.py
```

Test in browser: `http://your-server-ip:5000`

Press Ctrl+C to stop.

---

## Step 7: Configure Gunicorn

### 7.1 Test Gunicorn
```bash
cd ~/oil_business/backend
source venv/bin/activate
gunicorn --workers 4 --bind 0.0.0.0:5000 run:app
```

Test: `http://your-server-ip:5000`

Press Ctrl+C to stop.

### 7.2 Create Systemd Service

```bash
sudo nano /etc/systemd/system/gunicorn-oil-business.service
```

Copy content from `deployment/gunicorn.service` and update:
- `User=youruser` (your username)
- `WorkingDirectory=/home/youruser/oil_business/backend`
- `ExecStart` path to match your venv location

### 7.3 Enable and Start Service

```bash
sudo systemctl daemon-reload
sudo systemctl enable gunicorn-oil-business
sudo systemctl start gunicorn-oil-business
sudo systemctl status gunicorn-oil-business
```

Check logs if issues:
```bash
sudo journalctl -u gunicorn-oil-business -f
```

### 7.4 Fix Socket Permissions (if needed)

```bash
sudo chmod 666 ~/oil_business/backend/gunicorn.sock
# Or add nginx user to your group:
sudo usermod -aG youruser www-data
```

---

## Step 8: Configure Nginx

### 8.1 Create Nginx Configuration

```bash
sudo nano /etc/nginx/sites-available/oil_business
```

Copy content from `deployment/nginx.conf` and update:
- `server_name yourdomain.com www.yourdomain.com;`
- Paths in `location /static` and socket path

### 8.2 Enable Site

```bash
sudo ln -s /etc/nginx/sites-available/oil_business /etc/nginx/sites-enabled/
sudo nginx -t  # Test configuration
sudo systemctl restart nginx
```

### 8.3 Remove Default Site (Optional)

```bash
sudo rm /etc/nginx/sites-enabled/default
sudo nginx -t
sudo systemctl restart nginx
```

---

## Step 9: Configure Firewall

```bash
sudo ufw allow 'Nginx Full'
sudo ufw allow OpenSSH
sudo ufw enable
sudo ufw status
```

---

## Step 10: Setup SSL with Let's Encrypt

### 10.1 Install Certbot

```bash
sudo apt install -y certbot python3-certbot-nginx
```

### 10.2 Obtain Certificate

```bash
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

Follow prompts:
- Enter email
- Agree to terms
- Choose redirect HTTP to HTTPS (option 2)

### 10.3 Auto-Renewal Test

```bash
sudo certbot renew --dry-run
```

Certificates auto-renew via cron.

### 10.4 Update Nginx Config for HTTPS

Uncomment HTTPS server block in `/etc/nginx/sites-available/oil_business` and update paths.

---

## Step 11: Final Verification

1. **Test Website**: Visit `https://yourdomain.com`
2. **Test Admin**: Visit `https://yourdomain.com/admin/login`
3. **Check Services**:
   ```bash
   sudo systemctl status gunicorn-oil-business
   sudo systemctl status nginx
   ```

---

## Step 12: Maintenance Commands

### View Logs
```bash
# Gunicorn logs
sudo journalctl -u gunicorn-oil-business -f

# Nginx logs
sudo tail -f /var/log/nginx/error.log
sudo tail -f /var/log/nginx/access.log
```

### Restart Services
```bash
# Restart Gunicorn
sudo systemctl restart gunicorn-oil-business

# Restart Nginx
sudo systemctl restart nginx

# Restart both
sudo systemctl restart gunicorn-oil-business nginx
```

### Update Application
```bash
cd ~/oil_business
git pull  # or upload new files
cd backend
source venv/bin/activate
pip install -r requirements.txt  # if dependencies changed
sudo systemctl restart gunicorn-oil-business
```

### Check Service Status
```bash
sudo systemctl status gunicorn-oil-business
sudo systemctl status nginx
```

---

## Troubleshooting

### Issue: 502 Bad Gateway
**Solution:**
1. Check Gunicorn is running: `sudo systemctl status gunicorn-oil-business`
2. Check socket permissions: `ls -l ~/oil_business/backend/gunicorn.sock`
3. Check Nginx error log: `sudo tail -f /var/log/nginx/error.log`
4. Restart Gunicorn: `sudo systemctl restart gunicorn-oil-business`

### Issue: Permission Denied
**Solution:**
```bash
sudo chown -R youruser:www-data ~/oil_business
sudo chmod -R 755 ~/oil_business
```

### Issue: Database Errors
**Solution:**
```bash
cd ~/oil_business/backend
source venv/bin/activate
python3 -c "from app import create_app; from app.config import Config; app = create_app(Config)"
```

### Issue: Static Files Not Loading
**Solution:**
1. Check Nginx config static path
2. Verify file permissions
3. Check Nginx error log

### Issue: Can't Access Admin Panel
**Solution:**
1. Verify database has admin user
2. Check default credentials in `.env`
3. Reset admin: Delete `oil_business.db` and recreate

---

## Security Checklist

- [ ] Changed default admin password
- [ ] Set strong SECRET_KEY
- [ ] Enabled HTTPS (SSL)
- [ ] Configured firewall (UFW)
- [ ] Updated all packages
- [ ] Set proper file permissions
- [ ] Disabled root login (optional)
- [ ] Regular backups of database

---

## Backup Strategy

### Manual Backup
```bash
# Backup database
cp ~/oil_business/backend/oil_business.db ~/backups/oil_business_$(date +%Y%m%d).db

# Backup entire project
tar -czf ~/backups/oil_business_$(date +%Y%m%d).tar.gz ~/oil_business
```

### Automated Backup (Cron)
```bash
crontab -e
# Add: 0 2 * * * /path/to/backup-script.sh
```

---

## Performance Optimization

1. **Increase Gunicorn Workers**: Edit service file, change `--workers 4` to `--workers 8` (adjust based on CPU cores)
2. **Enable Nginx Caching**: Add caching directives in nginx.conf
3. **Use CDN**: For static assets (optional)
4. **Database Optimization**: Consider PostgreSQL for production

---

## Support

For issues:
1. Check logs first
2. Verify all paths in configs
3. Test services individually
4. Check firewall rules

---

**Deployment Complete!** 🎉

Your website should now be live at `https://yourdomain.com`

