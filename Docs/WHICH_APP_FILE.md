# Which app.py File to Use?

## 🎯 Answer: Use **app.py** (NOT app_cpanel.py)

---

## 📋 Comparison

### app.py ✅ USE THIS ONE
**Status**: Modified for cPanel  
**Ends with**:
```python
# cPanel WSGI Configuration
# Remove the if __name__ == '__main__' block for cPanel deployment
# The application is now WSGI-compatible and will be served by cPanel's Python application handler

# Initialize scheduler on startup (optional - can be disabled in config)
try:
    config = load_config()
    if config.get('schedule_enabled'):
        start_scheduler()
except Exception as e:
    print(f"Warning: Could not start scheduler: {e}")
```

**Why**: 
- ✅ Removed `if __name__ == '__main__'` block
- ✅ Removed `app.run()` development server
- ✅ WSGI-compatible for cPanel
- ✅ Ready for production

---

### app_cpanel.py ❌ DO NOT USE
**Status**: Old development version  
**Ends with**:
```python
if __name__ == '__main__':
    # Start scheduler if enabled
    config = load_config()
    if config.get('schedule_enabled'):
        start_scheduler()
    
    app.run(debug=True, host='0.0.0.0', port=5000)
```

**Why NOT**:
- ❌ Still has `if __name__ == '__main__'` block
- ❌ Still has `app.run()` development server
- ❌ NOT compatible with cPanel
- ❌ Will cause 503 errors on cPanel

---

## 🚀 What to Do

### Step 1: Delete app_cpanel.py
```bash
cd ~/public_html/wafid
rm app_cpanel..py
```

### Step 2: Use app.py
```bash
# Make sure app.py is in the directory
ls -la app.py

# Should show: app.py (modified for cPanel)
```

### Step 3: Verify app.py is Correct
```bash
# Check the end of app.py
tail -10 app.py

# Should show the cPanel WSGI configuration, NOT app.run()
```

### Step 4: Create wsgi.py
```bash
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

### Step 5: Restart in cPanel
1. Login to cPanel
2. Setup Python App
3. Click your WAFID application
4. Click **Restart**

---

## ✅ Verification

Check that app.py is correct:

```bash
cd ~/public_html/wafid

# Check for development server code (should NOT exist)
grep -n "app.run" app.py
# Should return: (nothing)

# Check for WSGI configuration (should exist)
grep -n "cPanel WSGI" app.py
# Should return: line number with "cPanel WSGI Configuration"

# Check for if __name__ == '__main__' (should NOT exist)
grep -n "if __name__" app.py
# Should return: (nothing)
```

---

## 📊 File Comparison

| Feature | app.py | app_cpanel.py |
|---------|--------|---------------|
| Has `if __name__ == '__main__'` | ❌ No | ✅ Yes |
| Has `app.run()` | ❌ No | ✅ Yes |
| WSGI compatible | ✅ Yes | ❌ No |
| For cPanel | ✅ Yes | ❌ No |
| For local dev | ❌ No | ✅ Yes |
| Status | ✅ Use | ❌ Delete |

---

## 🔧 Summary

**For cPanel deployment**:
- ✅ Use: **app.py** (modified version)
- ❌ Delete: **app_cpanel.py** (old version)
- ✅ Create: **wsgi.py** (WSGI entry point)

---

## 🆘 If You're Still Getting 503 Error

1. **Verify app.py is correct**:
   ```bash
   tail -10 ~/public_html/wafid/app.py
   ```
   Should show cPanel WSGI configuration, NOT `app.run()`

2. **Delete app_cpanel.py**:
   ```bash
   rm ~/public_html/wafid/app_cpanel..py
   ```

3. **Create wsgi.py**:
   ```bash
   cat > ~/public_html/wafid/wsgi.py << 'EOF'
   #!/usr/bin/env python3
   import sys, os
   sys.path.insert(0, os.path.dirname(__file__))
   from app import app
   application = app
   EOF
   ```

4. **Restart in cPanel**:
   - Setup Python App → Click app → Restart

5. **Check logs**:
   ```bash
   tail -20 ~/public_html/wafid/logs/passenger.log
   ```

---

**File Comparison Version**: 1.0  
**Last Updated**: February 2026

