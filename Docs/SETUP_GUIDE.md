# Complete Setup Guide - Wafid Medical Status Checker

## 📋 Table of Contents
1. [System Requirements](#system-requirements)
2. [Installation Steps](#installation-steps)
3. [First Run](#first-run)
4. [Configuration](#configuration)
5. [Verification](#verification)
6. [Troubleshooting Setup](#troubleshooting-setup)

---

## System Requirements

### Minimum Requirements
- **Operating System**: Windows 7/8/10/11, macOS 10.12+, Linux
- **Python**: Version 3.8 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **Disk Space**: 500MB free space
- **Internet**: Stable broadband connection
- **Browser**: Google Chrome (latest version)

### Software Prerequisites
1. **Python 3.8+**
   - Download from: https://www.python.org/downloads/
   - During installation, check "Add Python to PATH"

2. **Google Chrome**
   - Download from: https://www.google.com/chrome/
   - Must be installed before running the application

3. **pip** (Python Package Manager)
   - Usually comes with Python
   - Verify: `pip --version`

---

## Installation Steps

### Method 1: Automated Installation (Recommended)

#### Windows

1. **Download/Extract Project**
   ```
   Extract all files to a folder (e.g., C:\WafidChecker)
   ```

2. **Run Installation Script**
   ```
   Double-click: install.bat
   ```
   
   The script will:
   - Check Python installation
   - Install all dependencies
   - Create necessary directories
   - Verify setup

3. **Wait for Completion**
   ```
   Installation Complete!
   Press any key to continue...
   ```

#### macOS/Linux

1. **Open Terminal**
   ```bash
   cd /path/to/wafid-checker
   ```

2. **Make Scripts Executable**
   ```bash
   chmod +x install.sh
   ```

3. **Run Installation**
   ```bash
   ./install.sh
   ```

### Method 2: Manual Installation

#### Step 1: Verify Python

```bash
# Check Python version
python --version

# Should show: Python 3.8.x or higher
```

If Python is not installed:
- Windows: Download from python.org
- macOS: `brew install python3`
- Linux: `sudo apt-get install python3`

#### Step 2: Install Dependencies

```bash
# Navigate to project folder
cd /path/to/wafid-checker

# Install packages
pip install -r requirements.txt
```

Expected output:
```
Successfully installed Flask-3.0.0 pandas-2.1.4 selenium-4.16.0 ...
```

#### Step 3: Create Directories

```bash
# Windows
mkdir uploads results data static\css templates

# macOS/Linux
mkdir -p uploads results data static/css templates
```

#### Step 4: Verify Installation

```bash
# Check installed packages
pip list

# Should show all required packages
```

---

## First Run

### Starting the Application

#### Windows

**Option 1: Batch File**
```
Double-click: start.bat
```

**Option 2: Command Line**
```cmd
python app.py
```

#### macOS/Linux

```bash
python3 app.py
```

### Expected Output

```
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

### Accessing the Application

1. **Open Browser**
   - Chrome, Firefox, Safari, or Edge

2. **Navigate to**
   ```
   http://localhost:5000
   ```
   or
   ```
   http://127.0.0.1:5000
   ```

3. **You Should See**
   - Dashboard with statistics
   - Navigation menu
   - Welcome message

---

## Configuration

### Initial Configuration

#### 1. First Time Setup

When you first open the application:

1. **Guidelines Modal Appears**
   - Read the quick start guide
   - Click "Close" when done

2. **Dashboard Shows Zeros**
   - Normal for first run
   - Will update after processing

#### 2. Configure Schedule (Optional)

1. Go to **Schedule** page
2. Set preferences:
   ```
   Enable Schedule: OFF (initially)
   Check Interval: 2 hours
   Auto-Download PDF: OFF
   ```
3. Click **Save Configuration**

#### 3. Test with Sample File

1. Go to **Upload & Process**
2. Download sample file
3. Upload the sample
4. Process 1-2 records
5. Verify results

### Configuration Files

#### config.json (Auto-created)
Location: `data/config.json`

```json
{
  "schedule_enabled": false,
  "schedule_interval_hours": 2,
  "auto_download_pdf": false,
  "last_run": null
}
```

#### Customization Options

Edit `app.py` for advanced settings:

```python
# Maximum upload file size
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

# Upload folder
app.config['UPLOAD_FOLDER'] = 'uploads'

# Results folder
app.config['RESULTS_FOLDER'] = 'results'
```

---

## Verification

### Verify Installation

#### 1. Check Python Packages

```bash
pip list | grep -E "Flask|pandas|selenium|openpyxl|schedule"
```

Expected:
```
Flask                3.0.0
pandas               2.1.4
selenium             4.16.0
openpyxl             3.1.2
schedule             1.2.1
```

#### 2. Check Directory Structure

```
wafid-checker/
├── app.py ✓
├── wafid_scraper.py ✓
├── requirements.txt ✓
├── templates/ ✓
│   ├── base.html ✓
│   ├── index.html ✓
│   ├── upload.html ✓
│   ├── schedule.html ✓
│   └── history.html ✓
├── static/ ✓
│   └── css/
│       └── style.css ✓
├── uploads/ ✓
├── results/ ✓
└── data/ ✓
```

#### 3. Test Application

1. **Start Application**
   ```bash
   python app.py
   ```

2. **Open Browser**
   ```
   http://localhost:5000
   ```

3. **Check Pages**
   - Dashboard loads ✓
   - Upload page accessible ✓
   - Schedule page accessible ✓
   - History page accessible ✓

4. **Test Upload**
   - Upload sample file ✓
   - File validates ✓
   - Shows record count ✓

#### 4. Test Processing (Optional)

1. Upload sample file
2. Start processing
3. Wait for completion
4. Download results
5. Verify Excel file

---

## Troubleshooting Setup

### Common Installation Issues

#### Issue 1: Python Not Found

**Error:**
```
'python' is not recognized as an internal or external command
```

**Solution:**
1. Reinstall Python
2. Check "Add Python to PATH" during installation
3. Restart command prompt
4. Try `python3` instead of `python`

#### Issue 2: pip Not Found

**Error:**
```
'pip' is not recognized as an internal or external command
```

**Solution:**
```bash
# Windows
python -m pip install --upgrade pip

# macOS/Linux
python3 -m pip install --upgrade pip
```

#### Issue 3: Permission Denied

**Error:**
```
PermissionError: [Errno 13] Permission denied
```

**Solution:**
```bash
# Windows: Run as Administrator
# macOS/Linux: Use sudo
sudo pip install -r requirements.txt
```

#### Issue 4: Package Installation Fails

**Error:**
```
ERROR: Could not install packages due to an EnvironmentError
```

**Solution:**
```bash
# Use --user flag
pip install --user -r requirements.txt

# Or use virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

#### Issue 5: Chrome Driver Error

**Error:**
```
selenium.common.exceptions.WebDriverException: Message: 'chromedriver' executable needs to be in PATH
```

**Solution:**
1. Ensure Chrome browser is installed
2. Check internet connection (driver downloads automatically)
3. Try running as administrator
4. Manually download ChromeDriver if needed

#### Issue 6: Port Already in Use

**Error:**
```
OSError: [Errno 48] Address already in use
```

**Solution:**
```bash
# Find process using port 5000
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:5000 | xargs kill -9

# Or change port in app.py
app.run(port=5001)
```

#### Issue 7: Module Not Found

**Error:**
```
ModuleNotFoundError: No module named 'flask'
```

**Solution:**
```bash
# Reinstall dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

### Verification Checklist

Before first use, verify:

- [ ] Python 3.8+ installed
- [ ] pip working
- [ ] All packages installed
- [ ] Chrome browser installed
- [ ] All directories created
- [ ] Application starts without errors
- [ ] Browser can access localhost:5000
- [ ] Dashboard loads correctly
- [ ] Sample file can be uploaded
- [ ] No error messages in console

---

## Advanced Setup

### Using Virtual Environment (Recommended)

#### Create Virtual Environment

```bash
# Create venv
python -m venv venv

# Activate
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

#### Benefits
- Isolated dependencies
- No conflicts with other projects
- Easy to reset

### Running as Service (Advanced)

#### Windows Service

Use NSSM (Non-Sucking Service Manager):
```bash
nssm install WafidChecker "C:\Python\python.exe" "C:\WafidChecker\app.py"
nssm start WafidChecker
```

#### Linux Systemd

Create service file: `/etc/systemd/system/wafid.service`
```ini
[Unit]
Description=Wafid Medical Checker
After=network.target

[Service]
User=youruser
WorkingDirectory=/path/to/wafid-checker
ExecStart=/usr/bin/python3 app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable wafid
sudo systemctl start wafid
```

### Network Access

To access from other devices on network:

```python
# In app.py, change:
app.run(debug=True, host='0.0.0.0', port=5000)
```

Access from other devices:
```
http://YOUR_IP_ADDRESS:5000
```

---

## Post-Installation

### Next Steps

1. **Read Documentation**
   - QUICK_START.md for immediate use
   - USER_GUIDE.md for detailed instructions
   - README.md for technical details

2. **Test with Sample Data**
   - Use provided sample_passport_list.csv
   - Process 2-3 records
   - Verify results

3. **Configure for Your Needs**
   - Set schedule interval
   - Enable/disable PDF download
   - Customize settings

4. **Start Processing**
   - Prepare your data file
   - Upload and process
   - Monitor results

### Getting Help

If you encounter issues:

1. Check this guide
2. Review error messages
3. Check troubleshooting section
4. Test with sample data
5. Verify all requirements

---

## Quick Reference

### Start Application
```bash
# Windows
start.bat

# macOS/Linux
python3 app.py
```

### Stop Application
```
Press Ctrl+C in terminal
```

### Reinstall Dependencies
```bash
pip install -r requirements.txt --upgrade
```

### Reset Application
```bash
# Delete data files
rm -rf data/ uploads/ results/
# Restart application
```

---

## Support

For additional help:
- Read USER_GUIDE.md
- Check QUICK_START.md
- Review README.md
- Test with sample data

---

**Setup Version**: 2.0  
**Last Updated**: 2024  
**Status**: Complete

---

*You're now ready to use the Wafid Medical Status Checker!*
