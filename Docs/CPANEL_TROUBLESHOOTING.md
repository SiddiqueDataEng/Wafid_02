# cPanel Troubleshooting Guide - WAFID

## 🔧 Common Issues & Solutions

---

## Issue 1: Application Not Loading (404 or 500 Error)

### Symptoms
- Page shows "404 Not Found"
- Page shows "500 Internal Server Error"
- Application doesn't load at all

### Solutions

#### Solution 1A: Check File Permissions

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Fix permissions
chmod 755 .
chmod 755 app.py
chmod 755 wafid_scraper.py
chmod 755 passenger_wsgi.py
chmod 755 uploads results data logs
```

#### Solution 1B: Verify Python App Setup

1. In cPanel, click "Setup Python App"
2. Check if application listed
3. Check status (should be "Running")
4. If not running:
   - Click application
   - Click "Restart"
   - Wait 30 seconds
   - Refresh browser

#### Solution 1C: Check Error Logs

1. In cPanel, click "Error Log"
2. Look for recent errors
3. Common errors:
   - `ModuleNotFoundError` → Reinstall dependencies
   - `PermissionError` → Fix file permissions
   - `SyntaxError` → Check Python syntax

#### Solution 1D: Verify passenger_wsgi.py

1. In File Manager, open `passenger_wsgi.py`
2. Verify content:
   ```python
   import sys
   import os
   sys.path.insert(0, os.path.dirname(__file__))
   venv_path = os.path.join(os.path.dirname(__file__), 'venv')
   activate_this = os.path.join(venv_path, 'bin', 'activate_this.py')
   if os.path.exists(activate_this):
       with open(activate_this) as f:
           exec(f.read(), {'__file__': activate_this})
   from app import app as application
   ```
3. If incorrect, fix and save

#### Solution 1E: Check Virtual Environment

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Check if venv exists
ls -la venv/

# If not, create it
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Issue 2: Module Not Found Error

### Symptoms
```
ModuleNotFoundError: No module named 'flask'
ModuleNotFoundError: No module named 'pandas'
ModuleNotFoundError: No module named 'selenium'
```

### Solutions

#### Solution 2A: Reinstall Dependencies

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Activate virtual environment
source venv/bin/activate

# Reinstall all dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

#### Solution 2B: Check Python Version

```bash
# Check Python version
python3 --version

# Should show: Python 3.7.17 or higher
# If lower, contact hosting provider
```

#### Solution 2C: Verify requirements.txt

1. In File Manager, open `requirements.txt`
2. Should contain:
   ```
   Flask>=2.0.0,<3.0.0
   pandas>=1.1.0,<2.0.0
   selenium>=3.141.0,<4.0.0
   webdriver-manager>=3.8.0
   openpyxl>=3.0.0,<4.0.0
   schedule>=1.1.0
   Werkzeug>=2.0.0,<3.0.0
   ```
3. If missing packages, add them and reinstall

#### Solution 2D: Check Virtual Environment Activation

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Check if venv activated
which python

# Should show: /home/username/public_html/wafid/venv/bin/python

# If not, activate it
source venv/bin/activate
```

---

## Issue 3: Permission Denied Error

### Symptoms
```
PermissionError: [Errno 13] Permission denied
PermissionError: [Errno 13] Permission denied: 'uploads'
PermissionError: [Errno 13] Permission denied: 'data/config.json'
```

### Solutions

#### Solution 3A: Fix Directory Permissions

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Fix all permissions
chmod 755 .
chmod 755 uploads
chmod 755 results
chmod 755 data
chmod 755 logs
chmod 755 templates
chmod 755 static
chmod 755 venv
```

#### Solution 3B: Fix File Permissions

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Fix Python files
chmod 644 app.py
chmod 644 wafid_scraper.py
chmod 644 passenger_wsgi.py
chmod 644 requirements.txt
chmod 644 .htaccess
```

#### Solution 3C: Check File Ownership

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Check ownership
ls -la

# Should show: username username

# If not, fix ownership
chown -R username:username ~/public_html/wafid
```

#### Solution 3D: Fix Data Files

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Create data files with correct permissions
touch data/config.json
touch data/history.json
touch data/pending_records.json

chmod 644 data/config.json
chmod 644 data/history.json
chmod 644 data/pending_records.json
```

---

## Issue 4: Chrome Driver Error

### Symptoms
```
selenium.common.exceptions.WebDriverException: Message: 'chromedriver' executable needs to be in PATH
WebDriverException: Message: unknown error: Chrome failed to start
```

### Solutions

#### Solution 4A: Install Chrome

Contact your hosting provider and request:
- Google Chrome browser installation
- ChromeDriver installation

#### Solution 4B: Use Headless Mode

Edit `wafid_scraper.py`:

Find this line:
```python
options = webdriver.ChromeOptions()
```

Add after it:
```python
options.add_argument('--headless')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
```

#### Solution 4C: Use Firefox Instead

1. Contact hosting provider to install Firefox
2. Edit `wafid_scraper.py`:
   ```python
   from selenium import webdriver
   driver = webdriver.Firefox()  # Instead of Chrome
   ```

#### Solution 4D: Check webdriver-manager

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Activate virtual environment
source venv/bin/activate

# Reinstall webdriver-manager
pip install --upgrade webdriver-manager

# Test import
python3 -c "from webdriver_manager.chrome import ChromeDriverManager; print('OK')"
```

---

## Issue 5: Timeout Error

### Symptoms
```
TimeoutError: Message: timeout: Timed out receiving message from renderer
ConnectionError: Connection timeout
socket.timeout: timed out
```

### Solutions

#### Solution 5A: Increase Timeout

Edit `wafid_scraper.py`:

```python
# Find this line:
driver.set_page_load_timeout(10)

# Change to:
driver.set_page_load_timeout(30)  # 30 seconds

# Also add:
driver.set_script_timeout(30)
```

#### Solution 5B: Check Internet Connection

```bash
# SSH into server
ssh username@your-domain.com

# Test internet connection
ping google.com

# Should show responses
# If not, contact hosting provider
```

#### Solution 5C: Check Firewall Rules

Contact hosting provider to verify:
- Outbound connections allowed
- Port 443 (HTTPS) open
- No firewall blocking WAFID website access

#### Solution 5D: Reduce Concurrent Requests

Edit `app.py`:

```python
# Reduce number of workers
# In production, use:
# gunicorn --workers 2 --bind 0.0.0.0:5000 app:app
```

---

## Issue 6: SSL Certificate Error

### Symptoms
```
SSL: CERTIFICATE_VERIFY_FAILED
ssl.SSLError: [SSL: CERTIFICATE_VERIFY_FAILED]
```

### Solutions

#### Solution 6A: Verify AutoSSL Active

1. In cPanel, click "AutoSSL"
2. Check status (should be "Active")
3. If not active:
   - Click "Check for SSL"
   - Wait for certificate generation
   - Verify HTTPS works

#### Solution 6B: Manually Install Certificate

1. In cPanel, click "SSL/TLS"
2. Click "Manage SSL sites"
3. Select your domain
4. Install certificate

#### Solution 6C: Force HTTPS

Edit `app.py`:

```python
from flask import redirect, request

@app.before_request
def before_request():
    if not request.is_secure:
        url = request.url.replace('http://', 'https://', 1)
        return redirect(url, code=301)
```

#### Solution 6D: Disable SSL Verification (Temporary)

Edit `wafid_scraper.py`:

```python
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
```

**Note**: Only for testing, not recommended for production

---

## Issue 7: Database Connection Error

### Symptoms
```
DatabaseError: Connection refused
OperationalError: (2003, "Can't connect to MySQL server")
```

### Solutions

#### Solution 7A: Verify Database Created

1. In cPanel, click "MySQL Databases"
2. Check if database exists
3. If not, create new database

#### Solution 7B: Verify Database User

1. In cPanel, click "MySQL Databases"
2. Check if user exists
3. Check if user has permissions
4. If not, create user and grant permissions

#### Solution 7C: Check Database Credentials

Edit `app.py`:

```python
# Verify database connection string
# Should be: mysql://user:password@localhost/database
```

#### Solution 7D: Test Database Connection

```bash
# SSH into server
ssh username@your-domain.com

# Test MySQL connection
mysql -u username -p -h localhost database_name

# If successful, you'll see MySQL prompt
```

---

## Issue 8: File Upload Not Working

### Symptoms
- Upload button doesn't work
- File upload fails silently
- Error message: "File too large"

### Solutions

#### Solution 8A: Check Upload Folder Permissions

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Fix upload folder
chmod 755 uploads
chmod 755 results
chmod 755 data
```

#### Solution 8B: Check File Size Limit

Edit `app.py`:

```python
# Find this line:
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

# If needed, increase to:
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB
```

#### Solution 8C: Check PHP Upload Limits

In `.htaccess`:

```apache
php_value upload_max_filesize 50M
php_value post_max_size 50M
```

#### Solution 8D: Check Disk Space

1. In cPanel, click "Disk Usage"
2. Check available space
3. If low (<20%), delete old files or upgrade

---

## Issue 9: Application Slow or Unresponsive

### Symptoms
- Pages load slowly
- Processing takes too long
- Application times out

### Solutions

#### Solution 9A: Check Server Resources

1. In cPanel, click "Resource Usage"
2. Check CPU, memory, disk usage
3. If high, optimize or upgrade

#### Solution 9B: Optimize Python App

Edit `app.py`:

```python
# Enable caching
from flask_caching import Cache
cache = Cache(app, config={'CACHE_TYPE': 'simple'})

# Use pagination
@app.route('/api/history')
@cache.cached(timeout=300)
def get_history():
    # Return paginated results
    pass
```

#### Solution 9C: Enable Gzip Compression

1. In cPanel, click "Optimize Website"
2. Enable "Gzip Compression"
3. Enable "Caching"

#### Solution 9D: Reduce Processing Load

Edit `wafid_scraper.py`:

```python
# Process fewer records at once
# Add delay between requests
import time
time.sleep(1)  # 1 second delay between requests
```

---

## Issue 10: Cron Job Not Running

### Symptoms
- Scheduled tasks not executing
- Pending records not processing
- No cron job output

### Solutions

#### Solution 10A: Verify Cron Job Created

1. In cPanel, click "Cron Jobs"
2. Check if job listed
3. If not, create new job

#### Solution 10B: Check Cron Job Syntax

1. In cPanel, click "Cron Jobs"
2. Verify command syntax:
   ```
   cd /home/username/public_html/wafid && /usr/bin/python3 -c "from app import process_pending; process_pending()"
   ```

#### Solution 10C: Check Cron Job Logs

```bash
# SSH into server
ssh username@your-domain.com

# View cron logs
grep CRON /var/log/syslog

# Or check cPanel cron logs
tail -f /var/log/cron
```

#### Solution 10D: Test Cron Job Manually

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Activate virtual environment
source venv/bin/activate

# Run command manually
python3 -c "from app import process_pending; process_pending()"
```

---

## Issue 11: Email Not Sending

### Symptoms
- Email notifications not received
- No error messages
- Email feature not working

### Solutions

#### Solution 11A: Verify Email Account Created

1. In cPanel, click "Email Accounts"
2. Check if email account exists
3. If not, create new account

#### Solution 11B: Check SMTP Settings

Edit `app.py`:

```python
# Verify SMTP configuration
MAIL_SERVER = 'localhost'
MAIL_PORT = 25
MAIL_USERNAME = 'your-email@your-domain.com'
MAIL_PASSWORD = 'your-password'
```

#### Solution 11C: Test Email Sending

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Activate virtual environment
source venv/bin/activate

# Test email
python3 -c "
from flask_mail import Mail, Message
from app import app
mail = Mail(app)
msg = Message('Test', recipients=['test@example.com'])
mail.send(msg)
print('Email sent')
"
```

#### Solution 11D: Check Mail Logs

```bash
# SSH into server
ssh username@your-domain.com

# Check mail logs
tail -f /var/log/mail.log
```

---

## Issue 12: Application Crashes

### Symptoms
- Application stops working
- 500 error appears
- Application needs restart

### Solutions

#### Solution 12A: Check Error Logs

1. In cPanel, click "Error Log"
2. Look for error messages
3. Fix issues based on error

#### Solution 12B: Restart Application

1. In cPanel, click "Setup Python App"
2. Find your application
3. Click "Restart"
4. Wait 30 seconds
5. Refresh browser

#### Solution 12C: Check System Resources

```bash
# SSH into server
ssh username@your-domain.com

# Check memory usage
free -h

# Check disk usage
df -h

# Check CPU usage
top
```

#### Solution 12D: Increase Memory Limit

Edit `app.py`:

```python
# Add at top of file
import sys
sys.setrecursionlimit(10000)
```

---

## General Troubleshooting Steps

### Step 1: Check Error Logs
```bash
# SSH into server
ssh username@your-domain.com

# View error logs
tail -f ~/public_html/wafid/logs/error.log
```

### Step 2: Check cPanel Error Log
1. In cPanel, click "Error Log"
2. Look for recent errors

### Step 3: Restart Application
1. In cPanel, click "Setup Python App"
2. Click "Restart"

### Step 4: Check File Permissions
```bash
# SSH into server
ssh username@your-domain.com

# Check permissions
ls -la ~/public_html/wafid
```

### Step 5: Test Locally
```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Activate virtual environment
source venv/bin/activate

# Run app locally
python3 app.py
```

### Step 6: Contact Hosting Provider
If issue persists:
- Provide error messages
- Provide steps to reproduce
- Ask for server logs
- Request technical support

---

## Quick Reference

### Common Commands

```bash
# SSH into server
ssh username@your-domain.com

# Navigate to project
cd ~/public_html/wafid

# Activate virtual environment
source venv/bin/activate

# Deactivate virtual environment
deactivate

# Install dependencies
pip install -r requirements.txt

# View error logs
tail -f logs/error.log

# Check file permissions
ls -la

# Fix permissions
chmod 755 .
chmod 644 *.py

# Restart application
# In cPanel: Setup Python App → Restart

# Test application
curl https://your-domain.com/wafid
```

---

## Support

### Get Help

1. **Check this guide** - Most issues covered
2. **Check cPanel error logs** - Specific error messages
3. **Check application logs** - Application-specific errors
4. **Contact hosting provider** - Server-level issues
5. **Check GitHub issues** - Known issues and solutions

### Provide Information

When asking for help, provide:
- Error message (exact text)
- Steps to reproduce
- Server logs
- Application logs
- cPanel error logs
- Python version
- Hosting provider name

---

**Troubleshooting Guide Version**: 1.0  
**Last Updated**: February 2026  
**Status**: Complete

