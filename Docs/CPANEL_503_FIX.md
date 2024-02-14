# WAFID cPanel - 503 Service Unavailable - Fix Guide

## 🔴 Problem: 503 Service Unavailable

This means the application is not running or has crashed.

---

## 🔧 Step 1: Check Application Status in cPanel

1. **Login to cPanel**
2. **Go to: Setup Python App**
3. **Look for your WAFID application**
4. **Check status:**
   - If it says **"Running"** → Go to Step 2
   - If it says **"Stopped"** or **"Error"** → Click **Restart**

---

## 📋 Step 2: Check Passenger Log File

### Via cPanel:
1. **Setup Python App**
2. **Click on your WAFID application**
3. **Look for: "Passenger log file"**
4. **Click the log file path to view it**

### Via SSH:
```bash
# SSH into your account
ssh username@services.sattioes.com.pk

# View the log file
tail -100 ~/public_html/wafid/logs/passenger.log

# Or search for errors
grep -i error ~/public_html/wafid/logs/passenger.log | tail -20
```

---

## 🔍 Step 3: Common 503 Causes & Fixes

### Cause 1: Missing wsgi.py

**Error in logs:** "Cannot find application entry point"

**Fix:**
```bash
cd ~/public_html/wafid

# Create wsgi.py
cat > wsgi.py << 'EOF'
#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from app import app
application = app
EOF

# Set permissions
chmod 644 wsgi.py
```

Then restart in cPanel.

---

### Cause 2: Missing Dependencies

**Error in logs:** "ModuleNotFoundError: No module named 'flask'"

**Fix:**
```bash
cd ~/public_html/wafid

# Activate virtual environment
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt

# Verify installation
python -c "import flask; print(flask.__version__)"
```

Then restart in cPanel.

---

### Cause 3: Syntax Error in app.py

**Error in logs:** "SyntaxError" or "IndentationError"

**Fix:**
```bash
cd ~/public_html/wafid

# Check for syntax errors
python -m py_compile app.py

# If error, check the file
python -m py_compile app.py 2>&1 | head -20
```

If there's an error, the file may have been corrupted during upload. Re-upload app.py.

---

### Cause 4: Permission Issues

**Error in logs:** "Permission denied"

**Fix:**
```bash
cd ~/public_html/wafid

# Fix directory permissions
chmod 755 .
chmod 755 data uploads results logs

# Fix file permissions
chmod 644 *.py
chmod 644 requirements.txt
chmod 755 venv/bin/python*
```

Then restart in cPanel.

---

### Cause 5: Virtual Environment Issues

**Error in logs:** "No module named 'venv'" or Python version mismatch

**Fix:**
```bash
cd ~/public_html/wafid

# Remove old virtual environment
rm -rf venv

# Create new virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Verify
python -c "import flask; print('Flask OK')"
```

Then restart in cPanel.

---

### Cause 6: Wrong Python Version

**Error in logs:** "Python 3.7+ required" or version mismatch

**Fix:**
```bash
# Check Python version
python3 --version

# Should be 3.7 or higher
# If not, contact hosting provider to enable Python 3.7+
```

In cPanel Setup Python App, make sure you selected Python 3.7 or higher.

---

### Cause 7: Port/Configuration Issues

**Error in logs:** "Address already in use" or "Cannot bind to port"

**Fix:**
In cPanel Setup Python App:
1. Click your application
2. Click **Edit**
3. Check **Application startup file**: Should be `wsgi.py`
4. Check **Application entry point**: Should be `application`
5. Click **Save**
6. Click **Restart**

---

## 🔧 Step 4: Complete Diagnostic Check

Run this SSH command to check everything:

```bash
#!/bin/bash
cd ~/public_html/wafid

echo "=== DIAGNOSTIC CHECK ==="
echo ""
echo "1. Python Version:"
python3 --version

echo ""
echo "2. Virtual Environment:"
if [ -d "venv" ]; then
    echo "✓ venv exists"
else
    echo "✗ venv missing"
fi

echo ""
echo "3. Required Files:"
for file in app.py wsgi.py requirements.txt; do
    if [ -f "$file" ]; then
        echo "✓ $file exists"
    else
        echo "✗ $file missing"
    fi
done

echo ""
echo "4. Directories:"
for dir in data uploads results logs; do
    if [ -d "$dir" ]; then
        echo "✓ $dir exists"
    else
        echo "✗ $dir missing"
    fi
done

echo ""
echo "5. Syntax Check:"
source venv/bin/activate
python -m py_compile app.py && echo "✓ app.py syntax OK" || echo "✗ app.py has syntax error"

echo ""
echo "6. Dependencies:"
python -c "import flask; print('✓ Flask OK')" 2>/dev/null || echo "✗ Flask missing"
python -c "import pandas; print('✓ Pandas OK')" 2>/dev/null || echo "✗ Pandas missing"
python -c "import selenium; print('✓ Selenium OK')" 2>/dev/null || echo "✗ Selenium missing"

echo ""
echo "7. Recent Errors:"
tail -20 logs/passenger.log 2>/dev/null | grep -i error || echo "No recent errors"

echo ""
echo "=== END DIAGNOSTIC ==="
```

Save as `diagnostic.sh` and run:
```bash
chmod +x diagnostic.sh
./diagnostic.sh
```

---

## 🚀 Step 5: Complete Restart Procedure

If nothing above works, do a complete restart:

```bash
cd ~/public_html/wafid

# 1. Stop the application in cPanel
# Setup Python App → Click app → Restart

# 2. Wait 10 seconds
sleep 10

# 3. Check virtual environment
source venv/bin/activate

# 4. Verify dependencies
pip install -r requirements.txt

# 5. Check syntax
python -m py_compile app.py

# 6. Restart in cPanel again
# Setup Python App → Click app → Restart

# 7. Wait 10 seconds
sleep 10

# 8. Check logs
tail -50 logs/passenger.log
```

---

## 📝 Step 6: Check Passenger Log for Specific Errors

```bash
# View last 50 lines
tail -50 ~/public_html/wafid/logs/passenger.log

# Search for specific errors
grep "Error" ~/public_html/wafid/logs/passenger.log
grep "Exception" ~/public_html/wafid/logs/passenger.log
grep "Traceback" ~/public_html/wafid/logs/passenger.log
```

**Share the error output** and I can help fix it specifically.

---

## 🔄 Step 7: Verify wsgi.py is Correct

Check that wsgi.py exists and is correct:

```bash
cat ~/public_html/wafid/wsgi.py
```

Should show:
```python
#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from app import app
application = app
```

If not, recreate it:
```bash
cd ~/public_html/wafid
cat > wsgi.py << 'EOF'
#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from app import app
application = app
EOF
chmod 644 wsgi.py
```

---

## ✅ Verification Checklist

After fixing, verify:

- [ ] Python 3.7+ installed
- [ ] Virtual environment exists
- [ ] Dependencies installed
- [ ] app.py has no syntax errors
- [ ] wsgi.py exists and is correct
- [ ] All directories exist (data, uploads, results, logs)
- [ ] File permissions correct
- [ ] Application status shows "Running" in cPanel
- [ ] No errors in passenger.log
- [ ] URL accessible without 503 error

---

## 🆘 If Still Not Working

1. **Check passenger.log** for specific error message
2. **Share the error** with me
3. **Verify Python version** is 3.7+
4. **Verify wsgi.py** is correct
5. **Verify dependencies** are installed

---

## 📞 Quick Support

**Most Common Fixes:**

1. **Missing wsgi.py** → Create it (see Step 1)
2. **Missing dependencies** → Run `pip install -r requirements.txt`
3. **Syntax error** → Re-upload app.py
4. **Permission denied** → Run `chmod 755 ~/public_html/wafid`
5. **Virtual environment issue** → Recreate it

---

**503 Fix Guide Version**: 1.0  
**Last Updated**: February 2026

