# WAFID Deployment on cPanel - Complete Guide

## 📋 Table of Contents
1. [cPanel Overview](#cpanel-overview)
2. [Prerequisites](#prerequisites)
3. [Step-by-Step Setup](#step-by-step-setup)
4. [Configuration](#configuration)
5. [Troubleshooting](#troubleshooting)
6. [Maintenance](#maintenance)

---

## cPanel Overview

### What is cPanel?
cPanel is a web hosting control panel that simplifies server management. It provides:
- File management
- Database management
- Email management
- Domain management
- Application deployment
- SSL certificates
- Backups

### Why cPanel for WAFID?
- Easy to use (no command line needed)
- Automatic backups
- SSL certificates included
- Email support
- File management
- Database support
- Affordable hosting

### Hosting Requirements
- **Python Support**: 3.7.17+ (check with host)
- **Disk Space**: 1GB minimum
- **RAM**: 512MB minimum
- **Bandwidth**: Unlimited recommended
- **SSL**: Included (AutoSSL)

---

## Prerequisites

### Before You Start

1. **cPanel Hosting Account**
   - Purchase from hosting provider (GoDaddy, Bluehost, HostGator, etc.)
   - Verify Python support (3.7.17+)
   - Get cPanel login credentials

2. **Domain Name**
   - Already registered or register new one
   - Pointed to your hosting account

3. **SSH Access**
   - Request from hosting provider if not enabled
   - Get SSH credentials

4. **Local Files Ready**
   - All WAFID files prepared
   - requirements.txt updated
   - Configuration files ready

### Check Python Version

1. Login to cPanel
2. Go to **Terminal** (if available)
3. Run: `python3 --version`
4. Should show: Python 3.7.17 or higher

If Python not available:
- Contact hosting provider
- Request Python installation
- Or use alternative hosting

---

## Step-by-Step Setup

### Step 1: Access cPanel

#### Method A: Direct URL
```
https://your-domain.com:2083
or
https://your-hosting-ip:2083
```

#### Method B: Hosting Provider Portal
1. Login to hosting provider website
2. Find "cPanel" or "Control Panel"
3. Click to access cPanel

#### Login
- **Username**: Your cPanel username
- **Password**: Your cPanel password

---

### Step 2: Upload Project Files

#### Option A: Using File Manager (Easiest)

1. **Open File Manager**
   - In cPanel, click "File Manager"
   - Navigate to: `public_html` folder

2. **Create Project Folder**
   - Right-click → "Create New Folder"
   - Name: `wafid` (or your preferred name)

3. **Upload Files**
   - Enter the `wafid` folder
   - Click "Upload" button
   - Select all project files
   - Wait for upload to complete

4. **Verify Upload**
   - Check all files present:
     - app.py
     - wafid_scraper.py
     - requirements.txt
     - templates/ folder
     - static/ folder

#### Option B: Using FTP

1. **Get FTP Credentials**
   - In cPanel, click "FTP Accounts"
   - Create new FTP account or use default

2. **Connect with FTP Client**
   - Download: FileZilla (free)
   - Host: your-domain.com
   - Username: FTP username
   - Password: FTP password
   - Port: 21

3. **Upload Files**
   - Navigate to: `public_html/wafid`
   - Upload all project files

#### Option C: Using SSH (Advanced)

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to public_html
cd public_html

# Clone from GitHub
git clone https://github.com/SiddiqueDataEng/Wafid.git wafid

# Or upload via SCP
scp -r /local/path/wafid username@your-domain.com:~/public_html/
```

---

### Step 3: Create Virtual Environment

#### Using cPanel Terminal

1. **Open Terminal**
   - In cPanel, click "Terminal" (if available)
   - Or use SSH connection

2. **Navigate to Project**
   ```bash
   cd ~/public_html/wafid
   ```

3. **Create Virtual Environment**
   ```bash
   python3 -m venv venv
   ```

4. **Activate Virtual Environment**
   ```bash
   source venv/bin/activate
   ```

5. **Upgrade pip**
   ```bash
   pip install --upgrade pip
   ```

6. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

#### Expected Output
```
Successfully installed Flask-2.0.0 pandas-1.1.0 selenium-3.141.0 ...
```

---

### Step 4: Configure Python Application

#### Create .htaccess File

In `public_html/wafid/`, create `.htaccess`:

```apache
<IfModule mod_rewrite.c>
    RewriteEngine On
    RewriteCond %{REQUEST_FILENAME} !-f
    RewriteCond %{REQUEST_FILENAME} !-d
    RewriteRule ^(.*)$ app.py/$1 [L]
</IfModule>

# Disable directory listing
Options -Indexes

# Set Python path
SetEnv PYTHONPATH /home/username/public_html/wafid/venv/lib/python3.8/site-packages
```

#### Create Passenger Configuration

Create `public_html/wafid/passenger_wsgi.py`:

```python
import sys
import os

# Add project directory to path
sys.path.insert(0, os.path.dirname(__file__))

# Activate virtual environment
venv_path = os.path.join(os.path.dirname(__file__), 'venv')
activate_this = os.path.join(venv_path, 'bin', 'activate_this.py')

if os.path.exists(activate_this):
    with open(activate_this) as f:
        exec(f.read(), {'__file__': activate_this})

# Import Flask app
from app import app as application
```

---

### Step 5: Setup Python Application in cPanel

#### Method A: Using Setup Python App (Recommended)

1. **Open Setup Python App**
   - In cPanel, search for "Setup Python App"
   - Click on it

2. **Create New Application**
   - Click "Create Application"
   - Fill in details:
     - **Python version**: 3.8 or higher
     - **Application root**: `/home/username/public_html/wafid`
     - **Application URL**: `your-domain.com/wafid`
     - **Application startup file**: `passenger_wsgi.py`
     - **Application entry point**: `application`

3. **Create Application**
   - Click "Create"
   - Wait for configuration

4. **Verify**
   - Application should appear in list
   - Status should show "Running"

#### Method B: Manual Configuration

If "Setup Python App" not available:

1. **Enable Passenger**
   - Contact hosting provider
   - Request Passenger module enabled

2. **Create Configuration**
   - Follow Passenger documentation
   - Configure in cPanel

---

### Step 6: Create Necessary Directories

Using File Manager or Terminal:

```bash
# Create directories
mkdir -p ~/public_html/wafid/uploads
mkdir -p ~/public_html/wafid/results
mkdir -p ~/public_html/wafid/data
mkdir -p ~/public_html/wafid/logs

# Set permissions
chmod 755 ~/public_html/wafid/uploads
chmod 755 ~/public_html/wafid/results
chmod 755 ~/public_html/wafid/data
chmod 755 ~/public_html/wafid/logs
```

---

### Step 7: Configure Application Settings

#### Edit app.py

Change the last line from:
```python
if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
```

To:
```python
if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)
```

#### Create .env File

In `public_html/wafid/`, create `.env`:

```
FLASK_ENV=production
SECRET_KEY=your-very-secure-random-key-here
DEBUG=False
```

---

### Step 8: Setup SSL Certificate

#### Using AutoSSL (Automatic)

1. **Open AutoSSL**
   - In cPanel, click "AutoSSL"

2. **Check Status**
   - Should show "Active"
   - Certificate auto-renews

3. **Verify HTTPS**
   - Visit: `https://your-domain.com/wafid`
   - Should show secure connection

#### Manual SSL Setup

If AutoSSL not working:

1. **Generate Certificate**
   - In cPanel, click "SSL/TLS"
   - Click "Generate, view, upload, or delete SSL certificates"
   - Click "Generate a new certificate"
   - Fill in details
   - Click "Generate"

2. **Install Certificate**
   - In cPanel, click "SSL/TLS"
   - Click "Manage SSL sites"
   - Select your domain
   - Install certificate

---

### Step 9: Test Application

#### Access Application

1. **Open Browser**
   - Visit: `https://your-domain.com/wafid`

2. **Check Pages**
   - Dashboard loads ✓
   - Upload page accessible ✓
   - Schedule page accessible ✓
   - History page accessible ✓

3. **Test Upload**
   - Upload sample file
   - Should process without errors

4. **Check Logs**
   - In cPanel, click "Error Log"
   - Should show no critical errors

---

### Step 10: Setup Cron Jobs (Scheduling)

#### Create Scheduled Task

1. **Open Cron Jobs**
   - In cPanel, click "Cron Jobs"

2. **Add New Cron Job**
   - Click "Add New Cron Job"
   - Fill in details:
     - **Common Settings**: Custom
     - **Minute**: `0`
     - **Hour**: `*/2` (every 2 hours)
     - **Day**: `*`
     - **Month**: `*`
     - **Weekday**: `*`
     - **Command**: 
       ```
       cd /home/username/public_html/wafid && /usr/bin/python3 -c "from app import process_pending; process_pending()"
       ```

3. **Add Cron Job**
   - Click "Add New Cron Job"

#### Cron Schedule Examples

```
Every 2 hours:
0 */2 * * * command

Every 4 hours:
0 */4 * * * command

Every day at 2 AM:
0 2 * * * command

Every Monday at 3 AM:
0 3 * * 1 command
```

---

## Configuration

### Database Setup (Optional)

If using database for history:

1. **Create Database**
   - In cPanel, click "MySQL Databases"
   - Create new database
   - Create database user
   - Add user to database

2. **Update app.py**
   - Configure database connection
   - Update models if needed

### Email Configuration (Optional)

For email notifications:

1. **Create Email Account**
   - In cPanel, click "Email Accounts"
   - Create new email account

2. **Update app.py**
   - Configure SMTP settings
   - Add email notifications

### Backup Configuration

1. **Enable Backups**
   - In cPanel, click "Backup"
   - Configure backup schedule
   - Set backup location

2. **Manual Backup**
   - Click "Backup" in cPanel
   - Click "Download a Full Website Backup"
   - Wait for backup to complete
   - Download backup file

---

## Troubleshooting

### Issue 1: Application Not Loading

**Error**: 404 Not Found or 500 Internal Server Error

**Solution**:
1. Check file permissions
   ```bash
   chmod 755 ~/public_html/wafid
   chmod 755 ~/public_html/wafid/app.py
   ```

2. Check error logs
   - In cPanel, click "Error Log"
   - Look for error messages

3. Verify Python app setup
   - In cPanel, click "Setup Python App"
   - Check application status
   - Restart application

4. Check passenger_wsgi.py
   - Verify file exists
   - Verify syntax correct

### Issue 2: Module Not Found

**Error**: `ModuleNotFoundError: No module named 'flask'`

**Solution**:
1. Verify virtual environment activated
   ```bash
   source ~/public_html/wafid/venv/bin/activate
   ```

2. Reinstall dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Check Python version
   ```bash
   python3 --version
   ```

4. Verify pip installation
   ```bash
   pip --version
   ```

### Issue 3: Permission Denied

**Error**: `PermissionError: [Errno 13] Permission denied`

**Solution**:
1. Fix directory permissions
   ```bash
   chmod 755 ~/public_html/wafid
   chmod 755 ~/public_html/wafid/uploads
   chmod 755 ~/public_html/wafid/results
   chmod 755 ~/public_html/wafid/data
   ```

2. Fix file permissions
   ```bash
   chmod 644 ~/public_html/wafid/*.py
   chmod 644 ~/public_html/wafid/requirements.txt
   ```

3. Check file ownership
   ```bash
   ls -la ~/public_html/wafid
   ```

### Issue 4: Chrome Driver Error

**Error**: `selenium.common.exceptions.WebDriverException`

**Solution**:
1. Install Chrome
   ```bash
   # Contact hosting provider to install Chrome
   ```

2. Use headless mode
   - Edit wafid_scraper.py
   - Add: `options.add_argument('--headless')`

3. Use alternative browser
   - Install Firefox
   - Update wafid_scraper.py to use Firefox

### Issue 5: Timeout Error

**Error**: `TimeoutError` or `Connection timeout`

**Solution**:
1. Increase timeout in wafid_scraper.py
   ```python
   driver.set_page_load_timeout(30)  # 30 seconds
   ```

2. Check internet connection
   - Verify server has internet access
   - Check firewall rules

3. Reduce concurrent requests
   - Process fewer records at once
   - Increase processing time

### Issue 6: SSL Certificate Error

**Error**: `SSL: CERTIFICATE_VERIFY_FAILED`

**Solution**:
1. Verify AutoSSL active
   - In cPanel, click "AutoSSL"
   - Check status

2. Manually install certificate
   - In cPanel, click "SSL/TLS"
   - Install certificate

3. Update app.py
   ```python
   import ssl
   ssl._create_default_https_context = ssl._create_unverified_context
   ```

---

## Maintenance

### Daily Tasks

1. **Check Application Status**
   - Visit: `https://your-domain.com/wafid`
   - Verify dashboard loads

2. **Review Error Logs**
   - In cPanel, click "Error Log"
   - Check for errors

3. **Monitor Performance**
   - Check response time
   - Monitor CPU usage

### Weekly Tasks

1. **Review Metrics**
   - Check processing statistics
   - Review pending records

2. **Test Backup**
   - Verify backup completed
   - Test restore process

3. **Check Disk Space**
   - In cPanel, click "Disk Usage"
   - Ensure >20% free space

### Monthly Tasks

1. **Security Review**
   - Check SSL certificate validity
   - Review access logs

2. **Update Dependencies**
   ```bash
   source ~/public_html/wafid/venv/bin/activate
   pip install --upgrade -r requirements.txt
   ```

3. **Optimize Performance**
   - Review slow queries
   - Optimize database (if used)

### Quarterly Tasks

1. **Full Backup**
   - In cPanel, click "Backup"
   - Download full backup
   - Store securely

2. **Security Audit**
   - Review file permissions
   - Check for unauthorized access

3. **Capacity Planning**
   - Review disk usage trends
   - Plan for growth

---

## Performance Optimization

### Optimize Python App

1. **Enable Caching**
   ```python
   from flask_caching import Cache
   cache = Cache(app, config={'CACHE_TYPE': 'simple'})
   ```

2. **Reduce Database Queries**
   - Use pagination
   - Implement caching

3. **Optimize Images**
   - Compress static files
   - Use CDN if available

### Optimize Server

1. **Enable Gzip Compression**
   - In cPanel, click "Optimize Website"
   - Enable Gzip compression

2. **Enable Caching**
   - In cPanel, click "Optimize Website"
   - Enable caching

3. **Optimize Database**
   - In cPanel, click "MySQL Databases"
   - Optimize tables

---

## Security Hardening

### File Permissions

```bash
# Correct permissions
chmod 755 ~/public_html/wafid
chmod 644 ~/public_html/wafid/*.py
chmod 755 ~/public_html/wafid/uploads
chmod 755 ~/public_html/wafid/results
chmod 755 ~/public_html/wafid/data
```

### Disable Directory Listing

In `.htaccess`:
```apache
Options -Indexes
```

### Protect Sensitive Files

In `.htaccess`:
```apache
<FilesMatch "^(requirements|config|\.env)">
    Order allow,deny
    Deny from all
</FilesMatch>
```

### Enable HTTPS

1. Verify SSL certificate installed
2. Force HTTPS in app.py
   ```python
   @app.before_request
   def before_request():
       if not request.is_secure:
           url = request.url.replace('http://', 'https://', 1)
           return redirect(url, code=301)
   ```

---

## Backup & Recovery

### Automatic Backups

1. **Enable in cPanel**
   - Click "Backup"
   - Configure backup schedule
   - Set backup location

2. **Backup Frequency**
   - Daily recommended
   - Weekly minimum

### Manual Backup

1. **Download Backup**
   - In cPanel, click "Backup"
   - Click "Download a Full Website Backup"
   - Wait for backup to complete
   - Download file

2. **Store Backup**
   - Save to secure location
   - Keep multiple copies
   - Test restore process

### Restore from Backup

1. **Upload Backup**
   - In cPanel, click "Backup"
   - Click "Restore a Full Website Backup"
   - Select backup file
   - Click "Restore"

2. **Verify Restoration**
   - Check all files present
   - Test application
   - Verify data integrity

---

## Monitoring & Alerts

### Monitor Application

1. **Setup Monitoring**
   - Use external monitoring service
   - Monitor uptime
   - Monitor response time

2. **Setup Alerts**
   - Email alerts on errors
   - SMS alerts for critical issues
   - Slack notifications

### Monitor Server

1. **Check Resource Usage**
   - In cPanel, click "Resource Usage"
   - Monitor CPU, memory, disk

2. **Review Logs**
   - Error logs
   - Access logs
   - Application logs

---

## Support & Resources

### cPanel Documentation
- Official cPanel docs: https://docs.cpanel.net
- Python app setup: https://docs.cpanel.net/cpanel/software/setup-python-app/
- Passenger documentation: https://www.phusionpassenger.com/docs/

### Hosting Provider Support
- Contact hosting provider for:
  - Python version issues
  - Module installation
  - Server configuration
  - Performance issues

### WAFID Documentation
- See DEPLOYMENT_GUIDE.md for general deployment info
- See README.md for application details
- See USER_GUIDE.md for usage instructions

---

## Quick Reference

### Common cPanel Tasks

**Access cPanel**:
```
https://your-domain.com:2083
```

**SSH Access**:
```bash
ssh username@your-domain.com
```

**Activate Virtual Environment**:
```bash
source ~/public_html/wafid/venv/bin/activate
```

**Install Dependencies**:
```bash
pip install -r requirements.txt
```

**View Error Logs**:
```bash
tail -f ~/public_html/wafid/logs/error.log
```

**Restart Application**:
- In cPanel, click "Setup Python App"
- Click "Restart" button

**Check Application Status**:
- In cPanel, click "Setup Python App"
- Check status in list

---

## Checklist

### Pre-Deployment
- [ ] cPanel hosting account created
- [ ] Domain name configured
- [ ] SSH access enabled
- [ ] Python 3.7.17+ available
- [ ] All files prepared

### Deployment
- [ ] Files uploaded
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Python app configured
- [ ] Directories created
- [ ] SSL certificate installed
- [ ] Application tested

### Post-Deployment
- [ ] Application accessible
- [ ] All pages load
- [ ] File upload works
- [ ] Processing works
- [ ] Results download works
- [ ] Backups configured
- [ ] Monitoring active

### Maintenance
- [ ] Daily checks scheduled
- [ ] Weekly reviews scheduled
- [ ] Monthly updates scheduled
- [ ] Quarterly audits scheduled
- [ ] Backup tested

---

**cPanel Deployment Guide Version**: 1.0  
**Last Updated**: February 2026  
**Status**: Complete & Production Ready

