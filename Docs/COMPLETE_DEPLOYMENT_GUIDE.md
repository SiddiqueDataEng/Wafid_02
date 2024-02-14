# WAFID Medical Status Checker - Complete Deployment Guide

## 🎯 Final Status: Ready for Production

---

## 📋 What Has Been Completed

### ✅ Application Modified for cPanel
- **app.py** - Fixed with error handling for cPanel WSGI compatibility
- **requirements.txt** - Updated for Python 3.11.13
- **Error handling** - All imports and functions wrapped with try/except
- **Logging** - Full traceback logging for debugging

### ✅ Documentation Created
- Complete deployment guides for all platforms
- cPanel-specific troubleshooting guides
- Python 3.11.13 compatibility documentation
- Quick reference guides

---

## 🚀 Final Deployment Steps

### Step 1: Upload Files to cPanel

Upload these files to `~/public_html/wafid/`:
```
app.py (modified with error handling)
wafid_scraper.py
requirements.txt
templates/ (folder with all HTML files)
static/ (folder with CSS files)
```

**Via SSH:**
```bash
scp -r /path/to/wafid/* username@services.sattioes.com.pk:~/public_html/wafid/
```

**Via cPanel File Manager:**
1. Login to cPanel
2. File Manager → public_html
3. Create folder: wafid
4. Upload all files

---

### Step 2: Setup Virtual Environment

```bash
# SSH into your server
ssh username@services.sattioes.com.pk

# Navigate to application directory
cd ~/public_html/wafid

# Create virtual environment with Python 3.11
python3.11 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install all dependencies
pip install -r requirements.txt

# Verify installation
python -c "import flask, pandas, selenium, openpyxl, schedule; print('All modules OK')"
```

---

### Step 3: Create Required Directories

```bash
cd ~/public_html/wafid

# Create directories
mkdir -p data uploads results logs

# Set permissions
chmod 755 data uploads results logs
chmod 755 templates static
chmod 644 *.py requirements.txt
```

---

### Step 4: Create WSGI Entry Point

```bash
cd ~/public_html/wafid

cat > passenger_wsgi.py << 'EOF'
#!/usr/bin/env python3
import sys
import os

# Add application directory to Python path
sys.path.insert(0, os.path.dirname(__file__))

# Import Flask application
from app import app

# WSGI application object
application = app

# For debugging
if __name__ == "__main__":
    application.run()
EOF

chmod 644 passenger_wsgi.py
```

---

### Step 5: Configure in cPanel

1. **Login to cPanel**
2. **Go to: Setup Python App**
3. **Click: Create Application**
4. **Configure:**
   - **Python version**: 3.11 (or 3.11.13)
   - **Application root**: `/home/username/public_html/wafid`
   - **Application URL**: `services.sattioes.com.pk/wafid`
   - **Application startup file**: `passenger_wsgi.py`
   - **Application entry point**: `application`
   - **Passenger log file**: `/home/username/public_html/wafid/logs/passenger.log`
5. **Click: Create**

---

### Step 6: Restart Application

1. **In cPanel**: Setup Python App
2. **Find**: WAFID application
3. **Status**: Should show "Running"
4. **Click**: Restart
5. **Wait**: 10-15 seconds

---

### Step 7: Test Application

**Open in browser:**
```
https://services.sattioes.com.pk/wafid/
```

**Should see:**
- WAFID Medical Status Checker dashboard
- Statistics (initially zeros)
- Navigation menu
- No 500 or 503 errors

---

### Step 8: Verify Functionality

Test each feature:

1. **Dashboard** - Loads without errors
2. **Upload Page** - Accessible
3. **File Upload** - Try uploading sample CSV
4. **Text Paste** - Try pasting passport numbers
5. **Processing** - Start processing (if dependencies work)
6. **Schedule** - View schedule page
7. **History** - View history page

---

## 🔍 Troubleshooting

### Issue 1: 500 Internal Server Error

**Check logs:**
```bash
tail -50 ~/public_html/wafid/logs/passenger.log
```

**Common causes:**
- Missing dependencies
- Syntax error in app.py
- Missing wafid_scraper.py
- Permission issues

**Fix:**
```bash
source venv/bin/activate
pip install -r requirements.txt
python -m py_compile app.py
chmod 755 ~/public_html/wafid
```

---

### Issue 2: 503 Service Unavailable

**Causes:**
- Application not running
- Missing passenger_wsgi.py
- Wrong configuration in cPanel

**Fix:**
1. Check passenger_wsgi.py exists
2. Verify cPanel configuration
3. Restart application in cPanel
4. Check logs for errors

---

### Issue 3: 404 Not Found

**Causes:**
- Wrong URL
- Application URL not configured correctly

**Fix:**
- Use correct URL: `https://services.sattioes.com.pk/wafid/`
- Check cPanel Setup Python App → Application URL

---

### Issue 4: ModuleNotFoundError

**Error:** "No module named 'flask'" (or pandas, selenium, etc.)

**Fix:**
```bash
cd ~/public_html/wafid
source venv/bin/activate
pip install -r requirements.txt

# Verify each module
python -c "import flask; print('Flask OK')"
python -c "import pandas; print('Pandas OK')"
python -c "import selenium; print('Selenium OK')"
python -c "import openpyxl; print('OpenPyXL OK')"
python -c "import schedule; print('Schedule OK')"
```

---

### Issue 5: Permission Denied

**Fix:**
```bash
chmod 755 ~/public_html/wafid
chmod 755 ~/public_html/wafid/data
chmod 755 ~/public_html/wafid/uploads
chmod 755 ~/public_html/wafid/results
chmod 755 ~/public_html/wafid/logs
chmod 644 ~/public_html/wafid/*.py
```

---

## 📊 Verification Checklist

After deployment, verify:

### Application Status
- [ ] Application shows "Running" in cPanel
- [ ] URL loads without errors
- [ ] Dashboard displays correctly
- [ ] No 500/503 errors

### Functionality
- [ ] Upload page accessible
- [ ] File upload works
- [ ] Text paste works
- [ ] Schedule page loads
- [ ] History page loads

### Technical
- [ ] Python 3.11.13 confirmed
- [ ] All dependencies installed
- [ ] passenger_wsgi.py exists
- [ ] All directories created
- [ ] Permissions correct
- [ ] No errors in logs

### Files Present
- [ ] app.py (with error handling)
- [ ] wafid_scraper.py
- [ ] passenger_wsgi.py
- [ ] requirements.txt
- [ ] templates/ folder
- [ ] static/ folder
- [ ] venv/ folder
- [ ] data/ folder
- [ ] uploads/ folder
- [ ] results/ folder
- [ ] logs/ folder

---

## 📚 Documentation Reference

### Quick Start
- **DEPLOY_NOW.txt** - 5-step quick deploy
- **CPANEL_QUICK_DEPLOY.md** - Fast deployment guide

### Detailed Guides
- **CPANEL_SETUP_GUIDE.md** - Comprehensive setup
- **CPANEL_FIXED_APP.md** - Error handling details
- **PYTHON_3.11_SETUP.md** - Python 3.11 specific

### Troubleshooting
- **CPANEL_503_QUICK_FIX.md** - Fix 503 errors
- **FIX_500_ERROR.md** - Fix 500 errors
- **CPANEL_TROUBLESHOOTING.md** - General troubleshooting

### Reference
- **WHICH_APP_FILE.md** - Which file to use
- **FINAL_CPANEL_SETUP.md** - Complete setup
- **CPANEL_DEPLOYMENT_INDEX.md** - Documentation index

---

## 🎯 Key Points to Remember

### 1. Use app.py (NOT app_cpanel.py)
- app.py has error handling for cPanel
- app_cpanel.py is old development version

### 2. Python Version
- Use Python 3.11.13 (confirmed compatible)
- All dependencies updated for 3.11

### 3. WSGI Entry Point
- Use passenger_wsgi.py (NOT wsgi.py)
- Must import: `from app import app`
- Must expose: `application = app`

### 4. Virtual Environment
- Always activate before installing: `source venv/bin/activate`
- Install all dependencies: `pip install -r requirements.txt`

### 5. Permissions
- Directories: 755
- Python files: 644
- Logs folder: 755 (writable)

---

## 🔒 Security Checklist

Before going live:

- [ ] Change SECRET_KEY in app.py
- [ ] Set DEBUG=False (already done)
- [ ] Enable HTTPS (SSL certificate)
- [ ] Set proper file permissions
- [ ] Configure regular backups
- [ ] Monitor logs regularly
- [ ] Restrict upload folder access
- [ ] Use strong passwords

---

## 📈 Performance Optimization

### 1. cPanel Settings
- Increase Passenger processes (if memory allows)
- Increase timeout to 300 seconds
- Enable compression

### 2. Application Settings
- Disable scheduler if not needed
- Process fewer records at once
- Monitor memory usage

### 3. Caching
- Enable browser caching for static files
- Use CDN for static assets (optional)

---

## 🔄 Maintenance

### Daily
- Check application status
- Review error logs
- Monitor performance

### Weekly
- Check backup status
- Review metrics
- Test critical functions

### Monthly
- Update dependencies
- Security review
- Performance optimization

---

## 📞 Support Resources

### Documentation
- All guides in project folder
- Start with DEPLOY_NOW.txt

### External Resources
- cPanel Docs: https://documentation.cpanel.net
- Flask Docs: https://flask.palletsprojects.com
- Python Docs: https://docs.python.org

### Logs
- Passenger log: `~/public_html/wafid/logs/passenger.log`
- Error log: `~/public_html/wafid/logs/error.log`

---

## ✅ Final Summary

### What You Have
- ✅ WAFID Medical Status Checker application
- ✅ Modified for cPanel with error handling
- ✅ Python 3.11.13 compatible
- ✅ Complete documentation
- ✅ Troubleshooting guides

### What to Do
1. Upload files to cPanel
2. Setup virtual environment
3. Install dependencies
4. Create passenger_wsgi.py
5. Configure in cPanel
6. Restart application
7. Test URL
8. Verify functionality

### Expected Result
- Application loads at: `https://services.sattioes.com.pk/wafid/`
- Dashboard displays correctly
- All features accessible
- No 500/503 errors
- Ready for production use

---

**Complete Deployment Guide Version**: 1.0  
**Python Version**: 3.11.13 ✅  
**cPanel Compatible**: Yes ✅  
**Status**: Production Ready ✅  
**Last Updated**: February 2026

---

## 🎉 You're Ready to Deploy!

Follow the 8 steps above, and your WAFID application will be live on cPanel.

Good luck! 🚀

