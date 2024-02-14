# cPanel Quick Setup - WAFID in 30 Minutes

## ⚡ Quick Start (30 minutes)

### Step 1: Login to cPanel (2 minutes)

```
URL: https://your-domain.com:2083
Username: Your cPanel username
Password: Your cPanel password
```

---

### Step 2: Upload Files (5 minutes)

**Using File Manager:**

1. Click "File Manager"
2. Navigate to `public_html`
3. Create folder: `wafid`
4. Upload all project files
5. Verify upload complete

**Files to upload:**
- app.py
- wafid_scraper.py
- requirements.txt
- templates/ (folder)
- static/ (folder)
- passenger_wsgi.py (create new)

---

### Step 3: Create Virtual Environment (5 minutes)

**Using Terminal:**

1. Click "Terminal" in cPanel
2. Run these commands:

```bash
cd ~/public_html/wafid
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed Flask-2.0.0 pandas-1.1.0 ...
```

---

### Step 4: Create passenger_wsgi.py (2 minutes)

**Using File Manager:**

1. Click "File Manager"
2. Navigate to `public_html/wafid`
3. Create new file: `passenger_wsgi.py`
4. Paste this code:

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

---

### Step 5: Setup Python App (5 minutes)

**In cPanel:**

1. Search for "Setup Python App"
2. Click "Create Application"
3. Fill in:
   - **Python version**: 3.8 or higher
   - **Application root**: `/home/username/public_html/wafid`
   - **Application URL**: `your-domain.com/wafid`
   - **Application startup file**: `passenger_wsgi.py`
   - **Application entry point**: `application`
4. Click "Create"

---

### Step 6: Create Directories (2 minutes)

**Using Terminal:**

```bash
cd ~/public_html/wafid
mkdir -p uploads results data logs
chmod 755 uploads results data logs
```

---

### Step 7: Test Application (2 minutes)

**Open Browser:**

```
https://your-domain.com/wafid
```

**Check:**
- ✓ Dashboard loads
- ✓ No error messages
- ✓ All pages accessible

---

## ✅ Done!

Your WAFID application is now live on cPanel!

**Access at**: `https://your-domain.com/wafid`

---

## 🆘 Quick Troubleshooting

### Application Not Loading

```bash
# Check error logs
tail -f ~/public_html/wafid/logs/error.log

# Restart application
# In cPanel: Setup Python App → Restart
```

### Module Not Found

```bash
# Activate virtual environment
source ~/public_html/wafid/venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Permission Denied

```bash
# Fix permissions
chmod 755 ~/public_html/wafid
chmod 755 ~/public_html/wafid/uploads
chmod 755 ~/public_html/wafid/results
chmod 755 ~/public_html/wafid/data
```

---

## 📚 Full Documentation

For detailed information, see:
- **CPANEL_DEPLOYMENT_GUIDE.md** - Complete guide
- **DEPLOYMENT_GUIDE.md** - General deployment info
- **USER_GUIDE.md** - How to use the application

---

**Quick Setup Version**: 1.0  
**Time**: 30 minutes  
**Status**: Ready to Deploy

