# WAFID cPanel Deployment - Quick Guide

## ⚡ 5-Minute Quick Start

### Prerequisites
- cPanel hosting account with Python 3.7+ support
- SSH access enabled
- Domain name configured

---

## Step 1: Upload Files (2 minutes)

### Via SSH (Recommended)
```bash
# From your local machine
scp -r /path/to/wafid/* username@yourdomain.com:~/public_html/wafid/
```

### Via cPanel File Manager
1. Login to cPanel
2. File Manager → public_html
3. Create folder: `wafid`
4. Upload all files

---

## Step 2: Setup Virtual Environment (2 minutes)

SSH into your account:
```bash
cd ~/public_html/wafid

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create directories
mkdir -p data uploads results logs
chmod 755 data uploads results logs
```

---

## Step 3: Create WSGI File (1 minute)

Create file: `wsgi.py`

```python
#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from app import app
application = app
```

---

## Step 4: Configure in cPanel (1 minute)

1. **Login to cPanel**
2. **Go to: Setup Python App**
3. **Click: Create Application**
4. **Fill in:**
   - Python version: 3.7+ (latest available)
   - Application root: `/home/username/public_html/wafid`
   - Application URL: `yourdomain.com/wafid`
   - Application startup file: `wsgi.py`
   - Application entry point: `application`
5. **Click: Create**

---

## Step 5: Verify (1 minute)

1. Open browser
2. Go to: `https://yourdomain.com/wafid`
3. You should see the WAFID dashboard

---

## ✅ Done!

Your application is now live on cPanel.

---

## Common Issues

### Application Not Running
```bash
# Check Python
python3 --version

# Check dependencies
source venv/bin/activate
python -c "import flask"

# Restart in cPanel: Setup Python App → Click app → Restart
```

### Module Not Found
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Permission Denied
```bash
chmod 755 ~/public_html/wafid
chmod 755 ~/public_html/wafid/data
chmod 755 ~/public_html/wafid/uploads
chmod 755 ~/public_html/wafid/results
```

### Timeout Errors
In cPanel → Setup Python App → Edit → Increase Timeout to 300 seconds

---

## Next Steps

1. **Test Features**
   - Upload sample file
   - Process records
   - Download results

2. **Configure Settings**
   - Change SECRET_KEY in app.py
   - Set DEBUG=False
   - Configure schedule (optional)

3. **Setup Backups**
   - Use cPanel Backups
   - Or manual: `tar -czf backup.tar.gz ~/public_html/wafid/`

4. **Monitor**
   - Check logs: `tail -f ~/public_html/wafid/logs/passenger.log`
   - Monitor performance

---

## Detailed Guide

For more information, see: **CPANEL_SETUP_GUIDE.md**

---

**Quick Deploy Version**: 1.0  
**Last Updated**: February 2026

