# WAFID 503 Error - Quick Fix (5 Minutes)

## 🔴 You're Getting: 503 Service Unavailable

This means the application crashed or won't start.

---

## ⚡ Quick Fix (Try These in Order)

### Fix 1: Restart Application (30 seconds)

1. **Login to cPanel**
2. **Go to: Setup Python App**
3. **Find: WAFID application**
4. **Click: Restart**
5. **Wait 10 seconds**
6. **Refresh browser**

If still 503, continue to Fix 2.

---

### Fix 2: Check & Recreate wsgi.py (1 minute)

SSH into your account:
```bash
cd ~/public_html/wafid

# Check if wsgi.py exists
ls -la wsgi.py

# If missing or wrong, recreate it:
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

Then restart in cPanel.

---

### Fix 3: Reinstall Dependencies (2 minutes)

```bash
cd ~/public_html/wafid

# Activate virtual environment
source venv/bin/activate

# Reinstall all dependencies
pip install -r requirements.txt

# Verify Flask works
python -c "import flask; print('Flask OK')"
```

Then restart in cPanel.

---

### Fix 4: Fix Permissions (1 minute)

```bash
cd ~/public_html/wafid

# Fix directory permissions
chmod 755 .
chmod 755 data uploads results logs

# Fix file permissions
chmod 644 *.py
chmod 644 requirements.txt
```

Then restart in cPanel.

---

### Fix 5: Check Logs (1 minute)

```bash
cd ~/public_html/wafid

# View last 20 lines of log
tail -20 logs/passenger.log

# Look for error messages
grep -i error logs/passenger.log | tail -5
```

**Share any error messages** and I can help fix them.

---

## 🔍 Diagnostic Check (1 minute)

Run this to check everything:

```bash
cd ~/public_html/wafid

# Check Python
python3 --version

# Check virtual environment
source venv/bin/activate

# Check dependencies
python -c "import flask; import pandas; import selenium; print('All OK')"

# Check syntax
python -m py_compile app.py

# Check wsgi.py
cat wsgi.py | head -5
```

---

## ✅ Verification

After fixes, verify:

1. **In cPanel**: Setup Python App → Status should show "Running"
2. **In Browser**: https://services.sattioes.com.pk/wafid/ should load
3. **Check Logs**: `tail -10 ~/public_html/wafid/logs/passenger.log` should show no errors

---

## 📋 Most Common Causes

| Issue | Fix |
|-------|-----|
| Missing wsgi.py | Create it (Fix 2) |
| Missing dependencies | Reinstall (Fix 3) |
| Permission denied | Fix permissions (Fix 4) |
| Syntax error in app.py | Re-upload app.py |
| Virtual environment broken | Recreate venv |

---

## 🆘 If Still Not Working

1. **Run diagnostic**: `bash ~/public_html/wafid/diagnostic.sh`
2. **Check logs**: `tail -50 ~/public_html/wafid/logs/passenger.log`
3. **Share error message** with me
4. **I'll help fix it**

---

## 📞 Need Help?

1. Try fixes 1-5 above
2. Run diagnostic check
3. Share error messages
4. I'll provide specific fix

---

**Quick Fix Version**: 1.0  
**Last Updated**: February 2026

