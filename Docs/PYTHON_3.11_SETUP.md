# WAFID - Python 3.11.13 Setup Guide

## ✅ Python Version: 3.11.13

Great! Python 3.11.13 is fully supported and recommended.

---

## 📦 Updated Requirements

Your `requirements.txt` has been updated for Python 3.11.13:

```
Flask==3.0.0
pandas==2.1.4
numpy==1.26.2
selenium==4.16.0
webdriver-manager==4.0.1
openpyxl==3.1.2
schedule==1.2.1
Werkzeug==3.0.1
gunicorn==21.2.0
```

---

## 🚀 Installation for Python 3.11.13

### Step 1: Create Virtual Environment

```bash
cd ~/public_html/wafid

# Create virtual environment with Python 3.11
python3.11 -m venv venv

# Or if python3 points to 3.11:
python3 -m venv venv
```

### Step 2: Activate Virtual Environment

```bash
source venv/bin/activate
```

### Step 3: Upgrade pip

```bash
pip install --upgrade pip
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Verify Installation

```bash
# Check Python version
python --version
# Should show: Python 3.11.13

# Check Flask
python -c "import flask; print(f'Flask {flask.__version__}')"
# Should show: Flask 3.0.0

# Check Pandas
python -c "import pandas; print(f'Pandas {pandas.__version__}')"
# Should show: Pandas 2.1.4

# Check Selenium
python -c "import selenium; print(f'Selenium {selenium.__version__}')"
# Should show: Selenium 4.16.0

# Check all imports
python -c "import flask, pandas, selenium, openpyxl, schedule; print('All OK')"
```

---

## 🔧 cPanel Configuration for Python 3.11

### In cPanel Setup Python App:

1. **Python version**: Select **3.11** (or 3.11.13 if available)
2. **Application root**: `/home/username/public_html/wafid`
3. **Application URL**: `services.sattioes.com.pk/wafid`
4. **Application startup file**: `passenger_wsgi.py`
5. **Application entry point**: `application`

---

## 📝 Create passenger_wsgi.py for Python 3.11

```python
#!/usr/bin/env python3.11
import sys
import os

# Add application directory to Python path
sys.path.insert(0, os.path.dirname(__file__))

# Import Flask application
from app import app

# WSGI application object
application = app

# For debugging (optional)
if __name__ == "__main__":
    application.run()
```

---

## ✅ Advantages of Python 3.11.13

### Performance
- **25% faster** than Python 3.10
- **Better memory usage**
- **Faster startup time**

### Features
- Better error messages
- Improved type hints
- Enhanced asyncio
- Better exception handling

### Compatibility
- All WAFID dependencies fully supported
- Latest Flask 3.0 works perfectly
- Latest Pandas 2.1 optimized for 3.11
- Latest Selenium 4.16 compatible

---

## 🔍 Troubleshooting Python 3.11

### Issue 1: Module Not Found

```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt

# Verify
python -c "import flask"
```

### Issue 2: Wrong Python Version

```bash
# Check which Python is being used
which python
python --version

# Should show Python 3.11.13
# If not, recreate virtual environment:
rm -rf venv
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Issue 3: pip Issues

```bash
# Upgrade pip
python -m pip install --upgrade pip

# If still issues, use python -m pip:
python -m pip install -r requirements.txt
```

---

## 📊 Version Compatibility Matrix

| Package | Version | Python 3.11 | Status |
|---------|---------|-------------|--------|
| Flask | 3.0.0 | ✅ Full | Recommended |
| Pandas | 2.1.4 | ✅ Full | Optimized |
| NumPy | 1.26.2 | ✅ Full | Optimized |
| Selenium | 4.16.0 | ✅ Full | Latest |
| OpenPyXL | 3.1.2 | ✅ Full | Stable |
| Schedule | 1.2.1 | ✅ Full | Stable |
| Werkzeug | 3.0.1 | ✅ Full | Latest |
| Gunicorn | 21.2.0 | ✅ Full | Latest |

---

## 🚀 Quick Setup Commands

```bash
# Complete setup for Python 3.11.13
cd ~/public_html/wafid

# Create virtual environment
python3.11 -m venv venv

# Activate
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Create directories
mkdir -p data uploads results logs

# Set permissions
chmod 755 data uploads results logs

# Verify
python -c "import flask, pandas, selenium; print('All OK')"
```

---

## 📋 Post-Installation Checklist

- [ ] Python 3.11.13 confirmed
- [ ] Virtual environment created
- [ ] pip upgraded
- [ ] All dependencies installed
- [ ] All imports work
- [ ] passenger_wsgi.py created
- [ ] Directories created
- [ ] Permissions set
- [ ] cPanel configured
- [ ] Application restarted

---

## 🎯 Performance Tips for Python 3.11

### 1. Use Latest Packages
Python 3.11 works best with latest package versions (already in requirements.txt)

### 2. Enable Optimizations
```bash
# Run Python with optimizations
python -O app.py
```

### 3. Use Gunicorn Workers
```bash
# For production
gunicorn --workers 4 --bind 0.0.0.0:5000 app:app
```

---

## 🔒 Security Notes

Python 3.11.13 includes:
- Latest security patches
- Improved SSL/TLS handling
- Better cryptography support
- Enhanced input validation

---

## 📞 Support

If you encounter issues with Python 3.11.13:

1. **Check version**: `python --version`
2. **Verify virtual env**: `which python`
3. **Test imports**: `python -c "import flask"`
4. **Check logs**: `tail -50 logs/passenger.log`

---

**Python 3.11 Setup Guide Version**: 1.0  
**Last Updated**: February 2026  
**Status**: Production Ready

