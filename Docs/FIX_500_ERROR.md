# WAFID 500 Error - IMMEDIATE FIX

## 🔴 PROBLEMS IDENTIFIED

From stderr.log, there are 2 critical issues:

### Problem 1: Python Version Mismatch
```
PYTHONHOME = '/home/sattioe1/virtualenv/services.sattioes.com.pk/wafid/3.7'
program name = '/home/sattioe1/virtualenv/services.sattioes.com.pk/wafid/3.11/bin/python'
```
**Issue**: cPanel is configured for Python 3.7 but Python 3.11 is installed

### Problem 2: Numpy/Pandas Binary Incompatibility
```
ValueError: numpy.dtype size changed, may indicate binary incompatibility
```
**Issue**: Pandas and Numpy versions don't match

---

## ⚡ IMMEDIATE FIX (5 Minutes)

### Step 1: Fix Python Version in cPanel (2 minutes)

1. **Login to cPanel**
2. **Go to: Setup Python App**
3. **Click on your WAFID application**
4. **Click: Edit**
5. **Change Python version to: 3.11** (not 3.7)
6. **Click: Save**
7. **Click: Restart**

---

### Step 2: Reinstall Dependencies with Correct Versions (3 minutes)

SSH into your account:

```bash
cd /home/sattioe1/services.sattioes.com.pk/wafid

# Activate the CORRECT virtual environment (3.11, not 3.7)
source /home/sattioe1/virtualenv/services.sattioes.com.pk/wafid/3.11/bin/activate

# Uninstall pandas and numpy
pip uninstall -y pandas numpy

# Reinstall with compatible versions
pip install numpy==1.24.3
pip install pandas==2.0.3

# Reinstall all other dependencies
pip install -r requirements.txt

# Verify installation
python -c "import pandas; import numpy; print('OK')"
```

---

### Step 3: Update .htaccess (if exists)

Check if there's an .htaccess file:

```bash
cd /home/sattioe1/services.sattioes.com.pk/wafid
cat .htaccess
```

If it exists and has Python version references, update it:

```apache
# Python 3.11 Configuration
PassengerPython /home/sattioe1/virtualenv/services.sattioes.com.pk/wafid/3.11/bin/python

<IfModule mod_rewrite.c>
    RewriteEngine On
    RewriteBase /wafid/
    RewriteCond %{REQUEST_FILENAME} !-f
    RewriteCond %{REQUEST_FILENAME} !-d
    RewriteRule ^(.*)$ passenger_wsgi.py [L]
</IfModule>
```

---

### Step 4: Fix passenger_wsgi.py

The error shows it's using deprecated `imp` module. Update passenger_wsgi.py:

```bash
cd /home/sattioe1/services.sattioes.com.pk/wafid
cat > passenger_wsgi.py << 'EOF'
import sys
import os

# Add application directory to path
sys.path.insert(0, os.path.dirname(__file__))

# Import the Flask application
from app import app as application

# This is the WSGI application object
EOF
```

---

### Step 5: Restart Application

1. **In cPanel**: Setup Python App → Click WAFID → **Restart**
2. **Wait 10 seconds**
3. **Test**: https://services.sattioes.com.pk/wafid/

---

## 🔧 ALTERNATIVE: Complete Rebuild (10 minutes)

If above doesn't work, do a complete rebuild:

```bash
cd /home/sattioe1/services.sattioes.com.pk/wafid

# Remove old virtual environment
rm -rf /home/sattioe1/virtualenv/services.sattioes.com.pk/wafid/3.7
rm -rf /home/sattioe1/virtualenv/services.sattioes.com.pk/wafid/3.11

# Create new virtual environment with Python 3.11
python3.11 -m venv /home/sattioe1/virtualenv/services.sattioes.com.pk/wafid/3.11

# Activate it
source /home/sattioe1/virtualenv/services.sattioes.com.pk/wafid/3.11/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install compatible versions
pip install numpy==1.24.3
pip install pandas==2.0.3

# Install all other dependencies
pip install Flask==2.3.0
pip install selenium==4.15.0
pip install webdriver-manager==4.0.1
pip install openpyxl==3.1.2
pip install schedule==1.2.0
pip install Werkzeug==2.3.0

# Verify
python -c "import flask, pandas, selenium, openpyxl, schedule; print('All OK')"
```

Then update cPanel to use Python 3.11 and restart.

---

## 📝 Update requirements.txt

Update your requirements.txt to use compatible versions:

```txt
Flask==2.3.0
pandas==2.0.3
numpy==1.24.3
selenium==4.15.0
webdriver-manager==4.0.1
openpyxl==3.1.2
schedule==1.2.0
Werkzeug==2.3.0
```

---

## ✅ Verification

After fixes, verify:

```bash
# Check Python version
python --version
# Should show: Python 3.11.x

# Check pandas/numpy
python -c "import pandas; import numpy; print(f'Pandas: {pandas.__version__}, Numpy: {numpy.__version__}')"
# Should show compatible versions

# Check Flask
python -c "import flask; print(f'Flask: {flask.__version__}')"

# Test app syntax
python -m py_compile app.py
```

---

## 🎯 Summary of Changes

1. **Change Python version in cPanel from 3.7 to 3.11**
2. **Reinstall pandas and numpy with compatible versions**
3. **Update passenger_wsgi.py to not use deprecated `imp` module**
4. **Update .htaccess to point to Python 3.11**
5. **Restart application**

---

## 📞 If Still Not Working

Share the output of:

```bash
cd /home/sattioe1/services.sattioes.com.pk/wafid
source /home/sattioe1/virtualenv/services.sattioes.com.pk/wafid/3.11/bin/activate
python --version
pip list | grep -E "pandas|numpy|flask"
cat passenger_wsgi.py
tail -20 stderr.log
```

---

**Fix 500 Error Version**: 1.0  
**Last Updated**: February 2026

