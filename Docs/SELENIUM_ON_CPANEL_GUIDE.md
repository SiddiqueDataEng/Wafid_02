# Installing Selenium on cPanel - Complete Guide

## TL;DR

❌ **Not Recommended** - Very difficult on shared hosting
✅ **Better Options** - VPS or local scraping

## Why It's Difficult

### 1. Chrome/Chromium Installation
- Requires root access (you don't have on shared hosting)
- Needs system libraries (libX11, libgconf, etc.)
- Large download (~200MB)
- cPanel doesn't allow system package installation

### 2. Dependencies
Chrome needs these system libraries:
- libX11
- libXcomposite
- libXcursor
- libXdamage
- libXext
- libXi
- libXtst
- libnss3
- libcups2
- libXss1
- libXrandr2
- libasound2
- libpangocairo
- libatk1.0
- libgtk-3-0

You can't install these on shared hosting.

### 3. Display Server
Headless Chrome needs:
- Xvfb (X virtual framebuffer)
- Or use --headless flag (still needs libraries)

---

## Attempt 1: Chromium Binary (Unlikely to Work)

### Step 1: Download Chromium
```bash
cd ~/
wget https://commondatastorage.googleapis.com/chromium-browser-snapshots/Linux_x64/1000000/chrome-linux.zip
unzip chrome-linux.zip
```

### Step 2: Install Selenium
```bash
cd ~/public_html/wafid
pip install selenium webdriver-manager
```

### Step 3: Update wafid_scraper.py
```python
from selenium.webdriver.chrome.service import Service

chrome_binary = os.path.expanduser("~/chrome-linux/chrome")
chrome_options.binary_location = chrome_binary
```

### Step 4: Test
```bash
python -c "from wafid_scraper import WafidScraper; print('Works!')"
```

**Expected Result**: Will likely fail with library errors

---

## Attempt 2: Use ChromeDriver Only (Won't Work)

ChromeDriver needs Chrome browser installed. Can't work without it.

---

## Attempt 3: Contact Hosting Provider

### Email Template:
```
Subject: Request for Chrome/Chromium Installation

Hello,

I need to run Selenium WebDriver for web scraping in my Python application.
This requires Chrome or Chromium browser to be installed on the server.

Could you please:
1. Install Chrome/Chromium on the server
2. Or provide access to install it myself
3. Or suggest an alternative solution

Application path: ~/public_html/wafid/
Python version: 3.11.13

Thank you!
```

**Expected Response**: "Not available on shared hosting, please upgrade to VPS"

---

## Working Solutions

### Solution 1: Upgrade to VPS (Recommended)

**Providers:**
- DigitalOcean: $6/month
- Linode: $5/month
- Vultr: $6/month
- AWS Lightsail: $5/month

**Setup on VPS:**
```bash
# Install Chrome
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo dpkg -i google-chrome-stable_current_amd64.deb
sudo apt-get install -f

# Install Python packages
pip install selenium webdriver-manager

# Run application
python app.py
```

**Advantages:**
- Full control
- Can install anything
- Better performance
- Can run Selenium
- Can schedule tasks

### Solution 2: Use Selenium Grid Cloud

**Services:**
- BrowserStack ($29/month)
- Sauce Labs ($39/month)
- LambdaTest ($15/month)

**How it works:**
1. Your cPanel app sends request to cloud
2. Cloud runs Selenium with Chrome
3. Returns results to your app

**Example:**
```python
from selenium import webdriver

capabilities = {
    'browserName': 'Chrome',
    'browserVersion': 'latest',
}

driver = webdriver.Remote(
    command_executor='https://YOUR_USERNAME:YOUR_KEY@hub.browserstack.com/wd/hub',
    desired_capabilities=capabilities
)
```

### Solution 3: Local Scraping (Current Solution)

**What you're doing now:**
1. Run Selenium locally (your computer)
2. Upload results to cPanel
3. View through web interface

**Advantages:**
- Works immediately
- No additional cost
- Full Selenium functionality
- Easy to debug

**Disadvantages:**
- Manual process
- Need to keep computer running
- Can't fully automate

### Solution 4: Use Playwright (Alternative)

Playwright is similar to Selenium but easier to deploy:

```bash
pip install playwright
playwright install chromium
```

**Still requires:**
- System libraries
- Root access for installation
- Won't work on shared hosting

---

## Comparison

| Solution | Cost | Difficulty | Automation | Recommended |
|----------|------|------------|------------|-------------|
| Shared Hosting + Selenium | $0 | ❌ Impossible | ❌ No | ❌ No |
| VPS + Selenium | $5-10/mo | ✅ Easy | ✅ Yes | ✅ Yes |
| Cloud Selenium | $15-40/mo | ⚠️ Medium | ✅ Yes | ⚠️ Maybe |
| Local Scraping | $0 | ✅ Easy | ⚠️ Semi | ✅ Yes (temp) |

---

## Recommendation

### Immediate (Today)
Continue using local scraping:
```bash
python process_passports.py
```

### Short Term (This Week)
Set up automated upload:
```bash
# Create upload script
scp results/*.xlsx user@server:~/public_html/wafid/results/
```

### Long Term (This Month)
**Upgrade to VPS:**

1. **Choose Provider**: DigitalOcean ($6/month)
2. **Setup Server**: Ubuntu 22.04
3. **Install Chrome**: 
   ```bash
   sudo apt install google-chrome-stable
   ```
4. **Deploy App**: Same files, works immediately
5. **Enable Scheduling**: Cron jobs for automatic scraping

**Total Cost**: $6/month
**Setup Time**: 1-2 hours
**Result**: Fully automated system

---

## VPS Setup Guide (Quick)

### 1. Create VPS
- Go to DigitalOcean/Linode
- Create $6/month droplet
- Choose Ubuntu 22.04
- Get IP address

### 2. Install Dependencies
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python
sudo apt install python3 python3-pip python3-venv -y

# Install Chrome
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo dpkg -i google-chrome-stable_current_amd64.deb
sudo apt-get install -f -y

# Install Nginx (web server)
sudo apt install nginx -y
```

### 3. Deploy Application
```bash
# Upload files
scp -r wafid/ user@your-vps-ip:~/

# Install Python packages
cd ~/wafid
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run with Gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### 4. Configure Nginx
```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 5. Enable Auto-Start
```bash
# Create systemd service
sudo nano /etc/systemd/system/wafid.service
```

```ini
[Unit]
Description=Wafid Medical Checker
After=network.target

[Service]
User=your-user
WorkingDirectory=/home/your-user/wafid
Environment="PATH=/home/your-user/wafid/venv/bin"
ExecStart=/home/your-user/wafid/venv/bin/gunicorn -w 4 -b 0.0.0.0:5000 app:app

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable wafid
sudo systemctl start wafid
```

**Done!** Application runs 24/7 with full Selenium support.

---

## Conclusion

**On cPanel Shared Hosting:**
- ❌ Selenium installation: Not possible
- ❌ Chrome installation: Not possible
- ✅ Web interface: Works perfectly
- ✅ Local scraping: Works perfectly

**Best Solution:**
1. **Now**: Use local scraping
2. **Soon**: Upgrade to VPS ($6/month)
3. **Result**: Fully automated system

The $6/month VPS investment gives you:
- Full Selenium support
- Automatic scheduling
- Better performance
- Complete control
- Professional deployment

---

**Last Updated**: February 11, 2026
