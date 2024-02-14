# WAFID Medical Status Checker - cPanel Deployment

## 🎯 Overview

This guide covers deploying WAFID Medical Status Checker on cPanel hosting. The application has been modified to work with cPanel's Python application handler (Passenger).

---

## 📋 What Changed

### app.py Modifications

**Removed:**
```python
if __name__ == '__main__':
    config = load_config()
    if config.get('schedule_enabled'):
        start_scheduler()
    
    app.run(debug=True, host='0.0.0.0', port=5000)
```

**Why?** cPanel uses WSGI servers (Passenger), not Flask's development server.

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

**Why?** Gracefully initializes the scheduler without blocking the WSGI server.

---

## 🚀 Quick Deployment (5 Minutes)

### 1. Upload Files
```bash
scp -r /path/to/wafid/* username@yourdomain.com:~/public_html/wafid/
```

### 2. Setup Virtual Environment
```bash
ssh username@yourdomain.com
cd ~/public_html/wafid
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
mkdir -p data uploads results logs
```

### 3. Create wsgi.py
```python
#!/usr/bin/env python3
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from app import app
application = app
```

### 4. Configure in cPanel
1. Login to cPanel
2. Go to: **Setup Python App**
3. Click: **Create Application**
4. Configure:
   - Python version: 3.7+
   - Application root: `/home/username/public_html/wafid`
   - Application URL: `yourdomain.com/wafid`
   - Startup file: `wsgi.py`
   - Entry point: `application`
5. Click: **Create**

### 5. Access Application
Open: `https://yourdomain.com/wafid`

---

## 📚 Documentation

### For Quick Deployment
→ **CPANEL_QUICK_DEPLOY.md** (5 minutes)

### For Detailed Setup
→ **CPANEL_SETUP_GUIDE.md** (comprehensive)

### For Summary
→ **CPANEL_DEPLOYMENT_COMPLETE.md** (overview)

---

## ✅ Verification

After deployment, verify:

```bash
# Check application status in cPanel
# Setup Python App → Your app should show "Running"

# Test in browser
https://yourdomain.com/wafid

# Check logs
tail -f ~/public_html/wafid/logs/passenger.log
```

---

## 🔒 Security Checklist

- [ ] Change `SECRET_KEY` in app.py
- [ ] Set `DEBUG=False` in .env
- [ ] Set proper file permissions
- [ ] Enable HTTPS (SSL)
- [ ] Configure backups
- [ ] Monitor logs

---

## 🆘 Common Issues

### Application Won't Start
```bash
source venv/bin/activate
python -m py_compile app.py
pip install -r requirements.txt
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

## 📊 File Structure

```
~/public_html/wafid/
├── app.py (modified for cPanel)
├── wafid_scraper.py
├── wsgi.py (new - WSGI entry point)
├── requirements.txt
├── templates/
├── static/
├── venv/ (virtual environment)
├── data/ (config & history)
├── uploads/ (uploaded files)
├── results/ (processed results)
└── logs/ (application logs)
```

---

## 🎯 Next Steps

1. **Deploy** using CPANEL_QUICK_DEPLOY.md
2. **Test** all features
3. **Configure** settings
4. **Setup** backups
5. **Monitor** logs

---

## 📞 Support

- **Quick Deploy**: CPANEL_QUICK_DEPLOY.md
- **Detailed Guide**: CPANEL_SETUP_GUIDE.md
- **Troubleshooting**: CPANEL_SETUP_GUIDE.md → Troubleshooting section

---

**cPanel Deployment Version**: 1.0  
**Last Updated**: February 2026  
**Status**: Production Ready

