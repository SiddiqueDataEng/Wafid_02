# WAFID cPanel Deployment - Complete

## ✅ cPanel Modifications Complete

### Changes Made to app.py

**Removed:**
```python
if __name__ == '__main__':
    config = load_config()
    if config.get('schedule_enabled'):
        start_scheduler()
    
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

### Why These Changes?

1. **Removed `if __name__ == '__main__'`**: cPanel uses WSGI servers (Passenger), not the Flask development server
2. **Removed `app.run()`**: cPanel handles the server startup
3. **Added error handling**: Gracefully handles scheduler startup issues
4. **WSGI compatible**: Now works with cPanel's Python application handler

---

## 📚 Documentation Created

### 1. CPANEL_QUICK_DEPLOY.md
**Time**: 5 minutes  
**Best for**: Quick deployment

Contains:
- Step-by-step quick deployment
- 5 simple steps
- Common issues & fixes

**Start here for fastest deployment.**

---

### 2. CPANEL_SETUP_GUIDE.md
**Time**: Reference document  
**Best for**: Detailed information

Contains:
- Complete setup instructions
- Configuration details
- Troubleshooting guide
- Performance optimization
- Backup & maintenance
- Security checklist

**Read this for comprehensive information.**

---

## 🚀 Quick Deployment Steps

### Step 1: Upload Files
```bash
scp -r /path/to/wafid/* username@yourdomain.com:~/public_html/wafid/
```

### Step 2: Setup Virtual Environment
```bash
cd ~/public_html/wafid
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
mkdir -p data uploads results logs
```

### Step 3: Create WSGI File
Create `wsgi.py`:
```python
#!/usr/bin/env python3
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from app import app
application = app
```

### Step 4: Configure in cPanel
1. Go to: **Setup Python App**
2. Click: **Create Application**
3. Set:
   - Python version: 3.7+
   - Application root: `/home/username/public_html/wafid`
   - Application URL: `yourdomain.com/wafid`
   - Startup file: `wsgi.py`
   - Entry point: `application`
4. Click: **Create**

### Step 5: Verify
Open: `https://yourdomain.com/wafid`

---

## 📋 Deployment Checklist

### Pre-Deployment
- [ ] cPanel account with Python 3.7+ support
- [ ] SSH access enabled
- [ ] Domain configured
- [ ] All project files ready
- [ ] app.py modified for cPanel

### Deployment
- [ ] Files uploaded to cPanel
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Directories created (data, uploads, results, logs)
- [ ] wsgi.py created
- [ ] Python app configured in cPanel
- [ ] Application created successfully

### Post-Deployment
- [ ] Application accessible at URL
- [ ] Dashboard loads
- [ ] File upload works
- [ ] Processing works
- [ ] Results download works
- [ ] No errors in logs

### Security
- [ ] SECRET_KEY changed
- [ ] DEBUG=False set
- [ ] File permissions correct
- [ ] HTTPS enabled
- [ ] Backups configured

---

## 🔧 Configuration Files

### app.py (Modified)
- Removed development server code
- Added WSGI compatibility
- Ready for cPanel deployment

### wsgi.py (New)
- WSGI entry point for cPanel
- Imports Flask app
- Exposes `application` object

### requirements.txt (Unchanged)
- All dependencies listed
- Python 3.7.17+ compatible

---

## 📊 File Structure

```
~/public_html/wafid/
├── app.py (modified for cPanel)
├── wafid_scraper.py
├── wsgi.py (new - WSGI entry point)
├── requirements.txt
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── upload.html
│   ├── schedule.html
│   └── history.html
├── static/
│   └── css/
│       └── style.css
├── venv/ (virtual environment)
├── data/ (configuration & history)
├── uploads/ (uploaded files)
├── results/ (processed results)
└── logs/ (application logs)
```

---

## 🎯 Deployment Methods Comparison

| Method | Time | Difficulty | Best For |
|--------|------|-----------|----------|
| **cPanel** | 5-10 min | Easy | Shared hosting |
| **Local Network** | 5 min | Very Easy | Testing |
| **Docker** | 10 min | Easy | Development |
| **Heroku** | 15 min | Easy | Cloud |
| **DigitalOcean** | 30 min | Medium | Production |
| **AWS** | 45 min | Hard | Enterprise |

---

## 🔒 Security Considerations

### Before Going Live

1. **Change SECRET_KEY**
   ```python
   # In app.py, change:
   app.secret_key = 'wafid-medical-checker-secret-key-2024'
   # To a random secure key
   ```

2. **Set DEBUG=False**
   ```bash
   # Create .env file
   DEBUG=False
   FLASK_ENV=production
   ```

3. **Set File Permissions**
   ```bash
   chmod 755 ~/public_html/wafid
   chmod 755 ~/public_html/wafid/data
   chmod 755 ~/public_html/wafid/uploads
   chmod 755 ~/public_html/wafid/results
   chmod 644 ~/public_html/wafid/*.py
   ```

4. **Enable HTTPS**
   - Use cPanel's AutoSSL
   - Or install SSL certificate

5. **Configure Backups**
   - Use cPanel's backup feature
   - Or manual backups via SSH

---

## 🆘 Troubleshooting

### Application Won't Start
```bash
# Check Python version
python3 --version

# Check dependencies
source venv/bin/activate
python -c "import flask; print(flask.__version__)"

# Check for syntax errors
python -m py_compile app.py

# Restart in cPanel
# Setup Python App → Click app → Restart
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
1. In cPanel → Setup Python App
2. Click your application
3. Increase Timeout to 300 seconds
4. Click Save

### Static Files Not Loading
```bash
chmod 755 ~/public_html/wafid/static
chmod 644 ~/public_html/wafid/static/css/*
```

---

## 📈 Performance Tips

### 1. Optimize Python Settings
- In cPanel Setup Python App
- Increase Passenger processes (if memory allows)
- Increase timeout for long-running tasks

### 2. Enable Compression
Add to `.htaccess`:
```apache
<IfModule mod_deflate.c>
    AddOutputFilterByType DEFLATE text/html text/css application/javascript
</IfModule>
```

### 3. Cache Static Files
Add to `.htaccess`:
```apache
<IfModule mod_expires.c>
    ExpiresActive On
    ExpiresByType text/css "access plus 1 month"
    ExpiresByType application/javascript "access plus 1 month"
</IfModule>
```

---

## 📞 Support

### Documentation
- **Quick Deploy**: CPANEL_QUICK_DEPLOY.md
- **Detailed Guide**: CPANEL_SETUP_GUIDE.md
- **General Deployment**: DEPLOYMENT_GUIDE.md

### External Resources
- **cPanel Docs**: https://documentation.cpanel.net
- **Flask Docs**: https://flask.palletsprojects.com
- **Python Docs**: https://docs.python.org

---

## ✅ Verification Checklist

After deployment, verify:

- [ ] Application accessible at your URL
- [ ] Dashboard loads without errors
- [ ] Upload page works
- [ ] File upload successful
- [ ] Text paste works
- [ ] Processing completes
- [ ] Results download works
- [ ] Schedule page accessible
- [ ] History page shows records
- [ ] No 500 errors in logs
- [ ] Response time acceptable
- [ ] HTTPS working (if enabled)

---

## 🎉 You're Ready!

Your WAFID application is now deployed on cPanel.

### Next Steps:
1. Test all features
2. Configure settings
3. Setup backups
4. Monitor logs
5. Train users

---

## 📝 Important Notes

### Scheduling
- Background scheduling may not work reliably on shared hosting
- Use cPanel's Cron Jobs instead
- See CPANEL_SETUP_GUIDE.md for cron setup

### Chrome Driver
- May not be available on shared hosting
- Contact hosting provider if needed
- Or use headless mode

### Memory Limits
- Shared hosting has memory limits
- Process fewer records at once if needed
- Monitor memory usage in cPanel

### Backups
- Always backup before updates
- Use cPanel's backup feature
- Or manual backups via SSH

---

**cPanel Deployment Version**: 1.0  
**Last Updated**: February 2026  
**Status**: Complete & Production Ready

