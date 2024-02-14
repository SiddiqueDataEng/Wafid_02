# WAFID Medical Status Checker - cPanel Deployment Guide

## 📋 Table of Contents
1. [cPanel Requirements](#cpanel-requirements)
2. [Pre-Deployment Setup](#pre-deployment-setup)
3. [Step-by-Step Deployment](#step-by-step-deployment)
4. [Configuration](#configuration)
5. [Verification](#verification)
6. [Troubleshooting](#troubleshooting)

---

## cPanel Requirements

### Hosting Requirements
- **cPanel/WHM** hosting account
- **Python 3.7+** support (check with hosting provider)
- **SSH access** enabled
- **Sufficient disk space** (1GB minimum)
- **Sufficient memory** (512MB minimum)

### Check Python Version

SSH into your cPanel account:
```bash
python3 --version
```

Should show: `Python 3.7.x` or higher

If not available, contact your hosting provider to enable Python support.

---

## Pre-Deployment Setup

### Step 1: Create Application Directory

SSH into your cPanel account:
```bash
# Navigate to public_html or create a subdirectory
cd ~/public_html

# Create application directory
mkdir wafid
cd wafid
```

### Step 2: Upload Project Files

Upload all project files to the `wafid` directory:
- `app.py` (modified for cPanel)
- `wafid_scraper.py`
- `requirements.txt`
- `templates/` folder
- `static/` folder
- All other necessary files

**Via SSH (recommended):**
```bash
# From your local machine
scp -r /path/to/wafid/* username@yourdomain.com:~/public_html/wafid/
```

**Via cPanel File Manager:**
1. Login to cPanel
2. Go to File Manager
3. Navigate to public_html
4. Create folder: `wafid`
5. Upload all files

### Step 3: Create Virtual Environment

SSH into your cPanel account:
```bash
cd ~/public_html/wafid

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Create Necessary Directories

```bash
# Create data, uploads, and results directories
mkdir -p data uploads results logs

# Set permissions
chmod 755 data uploads results logs
```

---

## Step-by-Step Deployment

### Step 1: Create WSGI Entry Point

Create file: `wsgi.py`

```python
#!/usr/bin/env python3
import sys
import os

# Add the application directory to the Python path
sys.path.insert(0, os.path.dirname(__file__))

# Import the Flask app
from app import app

# This is the WSGI application object used by cPanel
application = app

if __name__ == "__main__":
    application.run()
```

### Step 2: Configure cPanel Python Application

1. **Login to cPanel**
2. **Go to: Setup Python App** (or Python Applications)
3. **Click: Create Application**
4. **Configure:**
   - **Python version**: 3.7+ (or latest available)
   - **Application root**: `/home/username/public_html/wafid`
   - **Application URL**: `yourdomain.com/wafid` or `wafid.yourdomain.com`
   - **Application startup file**: `wsgi.py`
   - **Application entry point**: `application`
   - **Passenger log file**: `/home/username/public_html/wafid/logs/passenger.log`

5. **Click: Create**

### Step 3: Verify Installation

After creation, cPanel will show:
- Application status: **Running**
- URL: Your configured URL
- Python version: 3.7+

### Step 4: Configure .htaccess (if needed)

If using a subdirectory, create `.htaccess` in the `wafid` folder:

```apache
<IfModule mod_rewrite.c>
    RewriteEngine On
    RewriteBase /wafid/
    RewriteCond %{REQUEST_FILENAME} !-f
    RewriteCond %{REQUEST_FILENAME} !-d
    RewriteRule ^(.*)$ index.py/$1 [L]
</IfModule>
```

---

## Configuration

### Step 1: Update app.py for cPanel

The app.py has been modified to work with cPanel. Key changes:

**Removed:**
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
```

**Added:**
```python
# cPanel WSGI Configuration
try:
    config = load_config()
    if config.get('schedule_enabled'):
        start_scheduler()
except Exception as e:
    print(f"Warning: Could not start scheduler: {e}")
```

### Step 2: Configure Environment Variables

Create `.env` file in the application directory:

```bash
cd ~/public_html/wafid
nano .env
```

Add:
```
FLASK_ENV=production
SECRET_KEY=your-very-secure-random-key-here
DEBUG=False
```

### Step 3: Update Configuration

Edit `data/config.json`:

```json
{
  "schedule_enabled": false,
  "schedule_interval_hours": 2,
  "auto_download_pdf": false,
  "last_run": null
}
```

**Note:** Scheduling may not work reliably on shared hosting. Use cPanel's Cron Jobs instead.

### Step 4: Set File Permissions

```bash
cd ~/public_html/wafid

# Set directory permissions
chmod 755 .
chmod 755 data uploads results logs
chmod 755 templates static

# Set file permissions
chmod 644 app.py wsgi.py requirements.txt
chmod 644 data/* uploads/* results/* 2>/dev/null || true
```

---

## Verification

### Step 1: Check Application Status

In cPanel:
1. Go to **Setup Python App**
2. Verify application shows **Running**
3. Check **Restart** button is available

### Step 2: Test Application

1. Open your browser
2. Navigate to: `https://yourdomain.com/wafid` (or your configured URL)
3. You should see the WAFID dashboard

### Step 3: Test Features

- [ ] Dashboard loads
- [ ] Upload page accessible
- [ ] File upload works
- [ ] Text paste works
- [ ] Processing starts
- [ ] Results generate
- [ ] Download works

### Step 4: Check Logs

View application logs in cPanel:
1. Go to **Setup Python App**
2. Click on your application
3. View **Passenger log file**

Or via SSH:
```bash
tail -f ~/public_html/wafid/logs/passenger.log
```

---

## Troubleshooting

### Issue 1: Application Not Running

**Error:** "Application failed to start"

**Solution:**
```bash
# Check Python version
python3 --version

# Check virtual environment
source ~/public_html/wafid/venv/bin/activate
python -c "import flask; print(flask.__version__)"

# Check for syntax errors
python -m py_compile app.py

# Restart application in cPanel
# Go to Setup Python App → Click your app → Restart
```

### Issue 2: Module Not Found

**Error:** "ModuleNotFoundError: No module named 'flask'"

**Solution:**
```bash
# Activate virtual environment
source ~/public_html/wafid/venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt

# Restart application in cPanel
```

### Issue 3: Permission Denied

**Error:** "Permission denied" when accessing files

**Solution:**
```bash
# Fix permissions
chmod 755 ~/public_html/wafid
chmod 755 ~/public_html/wafid/data
chmod 755 ~/public_html/wafid/uploads
chmod 755 ~/public_html/wafid/results
chmod 755 ~/public_html/wafid/logs

# Fix file permissions
chmod 644 ~/public_html/wafid/*.py
chmod 644 ~/public_html/wafid/requirements.txt
```

### Issue 4: Chrome Driver Error

**Error:** "WebDriverException: Message: 'chromedriver' executable needs to be in PATH"

**Solution:**
```bash
# Check if Chrome is installed
which chromium-browser || which google-chrome

# If not installed, contact hosting provider
# Or modify wafid_scraper.py to use headless mode
```

### Issue 5: Out of Memory

**Error:** "MemoryError" or "Killed"

**Solution:**
```bash
# Reduce worker processes in cPanel
# Go to Setup Python App → Edit → Reduce Passenger processes

# Or optimize code:
# - Process fewer records at once
# - Increase timeout in cPanel settings
```

### Issue 6: Timeout Errors

**Error:** "504 Gateway Timeout"

**Solution:**
1. In cPanel, go to **Setup Python App**
2. Click your application
3. Increase **Timeout** value (e.g., 300 seconds)
4. Click **Save**

### Issue 7: Static Files Not Loading

**Error:** CSS/JS files return 404

**Solution:**
```bash
# Check static folder exists
ls -la ~/public_html/wafid/static/

# Fix permissions
chmod 755 ~/public_html/wafid/static
chmod 644 ~/public_html/wafid/static/css/*

# Update Flask configuration in app.py
app.config['STATIC_FOLDER'] = 'static'
app.config['STATIC_URL_PATH'] = '/wafid/static'
```

### Issue 8: Upload Folder Permissions

**Error:** "Permission denied" when uploading files

**Solution:**
```bash
# Make uploads folder writable
chmod 777 ~/public_html/wafid/uploads
chmod 777 ~/public_html/wafid/results
chmod 777 ~/public_html/wafid/data
```

---

## Scheduling with cPanel Cron

Since background scheduling may not work reliably, use cPanel's Cron Jobs:

### Step 1: Create Cron Script

Create file: `cron_process_pending.py`

```python
#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, '/home/username/public_html/wafid')

from app import app, load_pending_records, save_pending_records, load_config, save_config
from wafid_scraper import WafidScraper
from datetime import datetime

with app.app_context():
    try:
        pending = load_pending_records()
        if pending:
            config = load_config()
            download_pdf = config.get('auto_download_pdf', False)
            
            result_dir = f"results/Pending_Recheck_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            os.makedirs(result_dir, exist_ok=True)
            
            scraper = WafidScraper(download_pdf=download_pdf, output_dir=result_dir)
            
            results = []
            still_pending = []
            
            for record in pending:
                result = scraper.check_single_passport(record['passport_no'])
                if result and result.get('Status') != 'No Record':
                    results.append(result)
                else:
                    still_pending.append(record)
            
            if results:
                scraper.save_to_excel(results, result_dir)
            
            save_pending_records(still_pending)
            
            config['last_run'] = datetime.now().isoformat()
            save_config(config)
            
            scraper.close()
            
            print(f"Processed {len(results)} records, {len(still_pending)} still pending")
    except Exception as e:
        print(f"Error: {e}")
```

### Step 2: Add Cron Job

1. In cPanel, go to **Cron Jobs**
2. Click **Add New Cron Job**
3. Configure:
   - **Common Settings**: Every 2 hours (or your preference)
   - **Command**: 
   ```bash
   /usr/bin/python3 /home/username/public_html/wafid/cron_process_pending.py
   ```
4. Click **Add New Cron Job**

---

## Performance Optimization

### 1. Enable Gzip Compression

Add to `.htaccess`:
```apache
<IfModule mod_deflate.c>
    AddOutputFilterByType DEFLATE text/html text/plain text/xml text/css text/javascript application/javascript
</IfModule>
```

### 2. Set Cache Headers

Add to `.htaccess`:
```apache
<IfModule mod_expires.c>
    ExpiresActive On
    ExpiresByType text/css "access plus 1 month"
    ExpiresByType application/javascript "access plus 1 month"
    ExpiresByType image/jpeg "access plus 1 year"
    ExpiresByType image/png "access plus 1 year"
</IfModule>
```

### 3. Optimize Python

In cPanel Setup Python App:
- Increase **Passenger processes** (if memory allows)
- Increase **Timeout** for long-running tasks
- Monitor **Memory usage**

---

## Backup & Maintenance

### Step 1: Regular Backups

```bash
# Backup application
cd ~/public_html
tar -czf wafid_backup_$(date +%Y%m%d).tar.gz wafid/

# Backup data only
tar -czf wafid_data_$(date +%Y%m%d).tar.gz wafid/data/ wafid/uploads/ wafid/results/
```

### Step 2: Monitor Logs

```bash
# View recent errors
tail -50 ~/public_html/wafid/logs/passenger.log

# Search for errors
grep ERROR ~/public_html/wafid/logs/passenger.log
```

### Step 3: Update Dependencies

```bash
cd ~/public_html/wafid
source venv/bin/activate
pip install --upgrade -r requirements.txt
```

---

## Security Checklist

- [ ] Change `SECRET_KEY` in app.py
- [ ] Set `DEBUG=False` in .env
- [ ] Set proper file permissions (755 for dirs, 644 for files)
- [ ] Enable HTTPS (SSL certificate)
- [ ] Restrict upload folder access
- [ ] Regular backups configured
- [ ] Logs monitored
- [ ] Dependencies updated

---

## Quick Reference

### SSH Commands

```bash
# Connect to cPanel
ssh username@yourdomain.com

# Navigate to app
cd ~/public_html/wafid

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Check logs
tail -f logs/passenger.log

# Restart app (via cPanel)
# Go to Setup Python App → Click app → Restart
```

### cPanel Steps

1. **Setup Python App** → Create Application
2. **Configure** → Set Python version, root, entry point
3. **Verify** → Check application is running
4. **Test** → Access your URL
5. **Monitor** → Check logs regularly

---

## Support

### Common Issues
- See **Troubleshooting** section above
- Check **Passenger log file** in cPanel
- Verify **Python version** compatibility
- Ensure **virtual environment** is activated

### Resources
- cPanel Documentation: https://documentation.cpanel.net
- Flask Documentation: https://flask.palletsprojects.com
- Python Documentation: https://docs.python.org

---

**cPanel Setup Guide Version**: 1.0  
**Last Updated**: February 2026  
**Status**: Production Ready

