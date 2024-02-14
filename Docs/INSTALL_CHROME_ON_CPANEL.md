# How to Install Chrome on cPanel Server

## 🎯 Goal
Make the WAFID scraper work directly from the web browser on cPanel, so users can process passports without needing a local machine.

## ⚠️ Current Problem
Your cPanel server shows:
```
/bin/sh: google-chrome: command not found
```

This means Chrome is NOT installed on the server.

## ✅ Solution Options

### Option 1: Contact Hosting Provider (Easiest)

**Contact**: services.sattioes.com.pk support

**What to ask**:
```
Hello,

I need Google Chrome browser installed on my hosting account for a web scraping application.

Server: services.sattioes.com.pk
Account: [your username]

Can you please install:
- google-chrome-stable (or chromium-browser)
- chromium-chromedriver

This is required for Selenium automation in my Python application.

Thank you!
```

**If they say YES**: They'll install Chrome and it will work automatically.

**If they say NO**: You need Option 2 or 3.

---

### Option 2: Upgrade to VPS/Dedicated Server (Recommended)

**Why VPS?**
- ✅ Full root access
- ✅ Can install Chrome yourself
- ✅ Can install any software
- ✅ Better performance
- ✅ More resources

**How to install Chrome on VPS** (CentOS/RHEL):
```bash
# SSH into your VPS
ssh username@services.sattioes.com.pk

# Install Chrome
sudo yum install -y wget
wget https://dl.google.com/linux/direct/google-chrome-stable_current_x86_64.rpm
sudo yum install -y ./google-chrome-stable_current_x86_64.rpm

# Verify installation
google-chrome --version

# Install ChromeDriver dependencies
sudo yum install -y libX11 libXcomposite libXcursor libXdamage libXext libXi libXtst cups-libs libXScrnSaver libXrandr alsa-lib pango atk at-spi2-atk gtk3

# Restart your Python application
```

**For Ubuntu/Debian VPS**:
```bash
# Update package list
sudo apt-get update

# Install Chrome
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo dpkg -i google-chrome-stable_current_amd64.deb
sudo apt-get install -f

# Verify installation
google-chrome --version

# Restart your Python application
```

---

### Option 3: Use Alternative Scraping Method (No Chrome Needed)

Instead of Selenium + Chrome, use **requests + BeautifulSoup** to scrape Wafid.

**Pros**:
- ✅ Works on shared hosting
- ✅ No Chrome needed
- ✅ Faster
- ✅ Less resources

**Cons**:
- ❌ Requires code rewrite
- ❌ May not work if Wafid uses JavaScript heavily
- ❌ May need to handle CAPTCHA differently

**I can help you rewrite the scraper** to use requests instead of Selenium if you want this option.

---

## 🔍 Check Your Hosting Type

**To find out what type of hosting you have**:

1. Login to cPanel
2. Look for "Server Information" or "System Information"
3. Check if you have:
   - **Shared Hosting**: Multiple users on same server, limited access
   - **VPS**: Virtual Private Server, root access
   - **Dedicated**: Full server, complete control

**Or contact your provider**:
```
What type of hosting do I have?
Do I have root/SSH access?
Can I install software like Chrome?
```

---

## 📊 Comparison

| Solution | Cost | Difficulty | Works on cPanel? |
|----------|------|------------|------------------|
| Ask provider to install Chrome | Free | Easy | ✅ Maybe |
| Upgrade to VPS | $10-50/mo | Medium | ✅ Yes |
| Rewrite without Chrome | Free | Hard | ✅ Yes |
| Keep current (local + web) | Free | Easy | ✅ Yes |

---

## 🚀 Recommended Path

### If you have budget:
1. **Upgrade to VPS** ($10-20/month)
2. Install Chrome yourself
3. Everything works automatically
4. Users can use web interface directly

### If you want to stay on shared hosting:
1. **Ask provider** to install Chrome (free, might work)
2. If they refuse, I can **rewrite the scraper** to work without Chrome
3. Or continue with current hybrid approach (web interface + local scraping)

---

## 💡 Quick Test: Do You Have SSH Access?

Try this to see if you have SSH access:

```bash
ssh your-username@services.sattioes.com.pk
```

**If it works**: You might be able to install Chrome yourself!

**If it doesn't work**: You're on shared hosting and need to contact provider.

---

## 📞 What to Tell Your Hosting Provider

**Email Template**:
```
Subject: Request to Install Google Chrome on Server

Hello Support Team,

I am running a Python web application on my hosting account that requires 
Google Chrome browser for web scraping functionality.

Account Details:
- Domain: services.sattioes.com.pk
- Username: [your username]
- Application: Python Flask app at /wafid/

Requirements:
- Google Chrome Stable (or Chromium)
- ChromeDriver
- Required dependencies for headless Chrome

Current Error:
/bin/sh: google-chrome: command not found

This is for a legitimate business application that checks medical status 
from the Wafid website for our clients.

Can you please install Chrome on the server, or let me know if I need to 
upgrade to a VPS plan to have this capability?

Thank you for your assistance!

Best regards,
[Your name]
```

---

## ⏱️ Timeline

**Option 1 (Ask Provider)**:
- Send email: 5 minutes
- Wait for response: 1-3 days
- If approved, installation: 1 hour
- Total: 1-3 days

**Option 2 (Upgrade to VPS)**:
- Order VPS: 30 minutes
- Setup: 1-2 hours
- Install Chrome: 30 minutes
- Migrate app: 1-2 hours
- Total: 1 day

**Option 3 (Rewrite Scraper)**:
- Code rewrite: 4-6 hours
- Testing: 2-3 hours
- Deployment: 1 hour
- Total: 1-2 days

---

## 🎯 My Recommendation

**Best solution for you**:

1. **First**: Contact your hosting provider and ask if they can install Chrome
   - Cost: Free
   - Time: 1-3 days
   - Success rate: 30-50%

2. **If they say no**: I can rewrite the scraper to work WITHOUT Chrome
   - Cost: Free (I'll help you)
   - Time: 1-2 days
   - Success rate: 90%
   - Works on shared hosting

3. **Long term**: Consider upgrading to VPS
   - Cost: $10-20/month
   - Full control
   - Better performance
   - Can install anything

---

## 🔧 Alternative: Rewrite Without Chrome

If you want me to rewrite the scraper to work without Chrome, I can:

**Use**:
- `requests` library (HTTP requests)
- `BeautifulSoup` (HTML parsing)
- No browser needed
- Works on shared hosting

**Changes needed**:
- Rewrite `wafid_scraper.py`
- Use HTTP requests instead of Selenium
- Parse HTML directly
- Handle forms and submissions

**Pros**:
- ✅ Works on shared hosting
- ✅ No Chrome needed
- ✅ Faster
- ✅ Less resources

**Cons**:
- ❌ May not work if Wafid uses heavy JavaScript
- ❌ May need to handle sessions/cookies carefully
- ❌ No PDF download automation (would need different approach)

**Would you like me to rewrite it this way?**

---

## 📋 Summary

**Current situation**:
- ❌ Chrome not installed on cPanel
- ❌ Scraper cannot run on server
- ✅ Web interface works fine

**To make it work on cPanel**:
1. Contact hosting provider → Ask to install Chrome
2. Upgrade to VPS → Install Chrome yourself
3. Rewrite scraper → Use requests instead of Selenium

**What do you want to do?**
- A) Contact hosting provider first?
- B) Upgrade to VPS?
- C) Rewrite scraper without Chrome?
- D) Keep current hybrid approach?

Let me know and I'll help you with the next steps!
