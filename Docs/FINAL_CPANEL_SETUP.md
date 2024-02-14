# WAFID cPanel - Final Setup Guide

## ✅ Clear Answer: Use **app.py**

---

## 📋 File Comparison

| Aspect | app.py | app_cpanel.py |
|--------|--------|---------------|
| **Status** | ✅ Modified for cPanel | ❌ Old development |
| **Has app.run()** | ❌ No | ✅ Yes |
| **Has if __name__** | ❌ No | ✅ Yes |
| **WSGI compatible** | ✅ Yes | ❌ No |
| **For cPanel** | ✅ Use | ❌ Delete |
| **Will work** | ✅ Yes | ❌ No (503 error) |

---

## 🚀 Complete Setup Steps

### Step 1: Clean Up Files

```bash
cd ~/public_html/wafid

# Delete old development version
rm app_cpanel..py

# Verify app.py exists
ls -la app.py
```

### Step 2: Verify app.py is Correct

```bash
# Check the end of app.py
tail -15 app.py

# Should show:
# cPanel WSGI Configuration
# try:
#     config = load_config()
#     if config.get('schedule_enabled'):
#         start_scheduler()
# except Exception as e:
#     print(f"Warning: Could not start scheduler: {e}")

# Should NOT show:
# if __name__ == '__main__':
#     app.run(debug=True, ...)
```

### Step 3: Create wsgi.py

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

# Verify it was created
cat wsgi.py
```

### Step 4: Setup Virtual Environment

```bash
cd ~/public_html/wafid

# Create virtual environment with Python 3.11
python3.11 -m venv venv

# Activate
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Verify
python -c "import flask, pandas, selenium; print('All OK')"
```

### Step 5: Create Directories

```bash
cd ~/public_html/wafid

mkdir -p data uploads results logs

# Set permissions
chmod 755 data uploads results logs
```

### Step 6: Configure in cPanel

1. **Login to cPanel**
2. **Go to: Setup Python App**
3. **Click: Create Application**
4. **Configure:**
   - **Python version**: 3.11 (or 3.11.13)
   - **Application root**: `/home/username/public_html/wafid`
   - **Application URL**: `services.sattioes.com.pk/wafid`
   - **Application startup file**: `wsgi.py`
   - **Application entry point**: `application`
5. **Click: Create**

### Step 7: Restart Application

1. **In cPanel**: Setup Python App
2. **Find**: WAFID application
3. **Click**: Restart
4. **Wait**: 10 seconds

### Step 8: Test

Open in browser: `https://services.sattioes.com.pk/wafid/`

Should load without 503 error.

---

## ✅ Verification Checklist

- [ ] app_cpanel.py deleted
- [ ] app.py verified (no app.run())
- [ ] wsgi.py created
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Directories created
- [ ] Permissions set
- [ ] cPanel configured
- [ ] Application restarted
- [ ] URL loads without 503 error

---

## 🔍 Troubleshooting

### Still Getting 503 Error?

```bash
cd ~/public_html/wafid

# 1. Check app.py is correct
tail -10 app.py | grep -i "cpanel\|wsgi"
# Should show: cPanel WSGI Configuration

# 2. Check wsgi.py exists
ls -la wsgi.py
# Should show: wsgi.py

# 3. Check virtual environment
source venv/bin/activate
python -c "import flask"
# Should show: (no error)

# 4. Check logs
tail -50 logs/passenger.log
# Look for error messages

# 5. Restart in cPanel
# Setup Python App → Click app → Restart
```

### Common Issues

**Issue**: "ModuleNotFoundError: No module named 'flask'"
```bash
source venv/bin/activate
pip install -r requirements.txt
```

**Issue**: "Permission denied"
```bash
chmod 755 ~/public_html/wafid
chmod 755 ~/public_html/wafid/data
chmod 755 ~/public_html/wafid/uploads
chmod 755 ~/public_html/wafid/results
```

**Issue**: "Cannot find wsgi.py"
```bash
cd ~/public_html/wafid
cat > wsgi.py << 'EOF'
#!/usr/bin/env python3
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from app import app
application = app
EOF
chmod 644 wsgi.py
```

---

## 📊 File Structure

```
~/public_html/wafid/
├── app.py ✅ (use this)
├── wsgi.py ✅ (create this)
├── wafid_scraper.py
├── requirements.txt
├── templates/
├── static/
├── venv/
├── data/
├── uploads/
├── results/
└── logs/
```

---

## 🎯 Summary

**For cPanel deployment with Python 3.11.13:**

1. ✅ Use: **app.py** (modified for cPanel)
2. ❌ Delete: **app_cpanel.py** (old version)
3. ✅ Create: **wsgi.py** (WSGI entry point)
4. ✅ Setup: Virtual environment with Python 3.11
5. ✅ Install: Dependencies from requirements.txt
6. ✅ Configure: In cPanel Setup Python App
7. ✅ Restart: Application in cPanel
8. ✅ Test: Access your URL

---

## 📞 Support

If you encounter issues:

1. **Read**: WHICH_APP_FILE.md
2. **Read**: CPANEL_503_QUICK_FIX.md
3. **Run**: `bash diagnostic.sh`
4. **Check**: `tail -50 logs/passenger.log`

---

**Final Setup Guide Version**: 1.0  
**Python Version**: 3.11.13 ✅
**cPanel Version**: 3.11.13 ✅
**Status**: Ready for Production

