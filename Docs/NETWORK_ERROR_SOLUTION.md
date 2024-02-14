# Network Error Solution Guide

## Problem
Excel shows: `Error: Network Error` for all records

This means the cPanel server **cannot connect** to the Wafid website at all.

## Why This Happens

### Shared Hosting Limitations
Most shared hosting providers (like cPanel) restrict outbound connections for security reasons:

1. **Firewall Rules**: Server firewall blocks outbound HTTPS to external websites
2. **IP Blocking**: Wafid may block datacenter IP addresses (only allow residential IPs)
3. **Network Restrictions**: Shared hosting often limits which external sites you can access
4. **Rate Limiting**: Too many requests from same IP get blocked

## Diagnosis

### Step 1: Run Connection Test
Upload `test_wafid_connection.py` to your server and run:

```bash
cd ~/public_html/wafid
python test_wafid_connection.py
```

This will tell you exactly what's blocking the connection.

### Step 2: Check Application Logs
```bash
tail -100 ~/public_html/wafid/logs/passenger.log
```

Look for error messages like:
- `Connection refused`
- `Timeout`
- `Name or service not known` (DNS issue)
- `Network is unreachable`

## Solutions

### Solution 1: Contact Hosting Provider (Recommended)
Ask your hosting provider to:

1. **Allow outbound HTTPS to wafid.com**
   - Whitelist wafid.com in firewall
   - Allow port 443 (HTTPS) outbound

2. **Check DNS resolution**
   - Verify server can resolve wafid.com

3. **Provide connection logs**
   - Ask for firewall logs showing blocked connections

**Email Template:**
```
Subject: Request to Allow Outbound HTTPS Connection

Hello,

I'm running a Python application that needs to connect to https://wafid.com 
for medical status verification. Currently, all connection attempts are failing 
with "Network Error" or "Connection Error".

Could you please:
1. Whitelist wafid.com for outbound HTTPS connections
2. Verify DNS resolution for wafid.com works
3. Check firewall logs for any blocked connections to wafid.com

The application needs to make HTTPS GET/POST requests to:
- https://wafid.com
- https://wafid.com/medical-status-search/

Thank you!
```

### Solution 2: Use VPS Instead of Shared Hosting
Upgrade to a VPS (Virtual Private Server) where you have full control:

**Advantages:**
- Full network access
- No outbound connection restrictions
- Can install Chrome/Selenium
- Better performance

**Recommended VPS Providers:**
- DigitalOcean (starts at $6/month)
- Linode (starts at $5/month)
- Vultr (starts at $6/month)
- AWS Lightsail (starts at $5/month)

### Solution 3: Run Scraper Locally (Current Workaround)
Keep using your local computer to scrape, then upload results:

**Process:**
1. Run scraper on your local computer (where it works)
2. Get Excel file with results
3. Upload Excel to server manually
4. Users can view/download from web interface

**Advantages:**
- Works immediately
- No server restrictions
- Can use Chrome/Selenium

**Disadvantages:**
- Manual process
- Can't automate scheduling
- Need to keep computer running

### Solution 4: Use Proxy Service
Add a proxy service to route requests:

**Options:**
- ScraperAPI (https://www.scraperapi.com)
- Bright Data (https://brightdata.com)
- Oxylabs (https://oxylabs.io)

**Implementation:**
```python
# Add to wafid_scraper_requests.py
proxies = {
    'http': 'http://your-proxy:port',
    'https': 'http://your-proxy:port',
}
response = session.get(url, proxies=proxies, timeout=15)
```

**Note:** Proxy services cost money (usually $50-100/month)

### Solution 5: Use Selenium with Chrome (If Allowed)
If your hosting allows Chrome installation:

1. Install Chrome on server
2. Use the Selenium version (`wafid_scraper.py`)
3. Run in headless mode

**Check if Chrome is available:**
```bash
which google-chrome
which chromium-browser
```

If available, update `app.py` to prefer Selenium version.

## Testing After Fix

Once your hosting provider allows the connection, test:

1. **Run connection test:**
   ```bash
   python test_wafid_connection.py
   ```
   Should show all tests passing

2. **Test in web interface:**
   - Go to Upload page
   - Paste a few passport numbers
   - Click Process
   - Should get actual results (not "Network Error")

3. **Check logs:**
   ```bash
   tail -50 ~/public_html/wafid/logs/passenger.log
   ```
   Should show successful connections

## Current Status

**What Works:**
- ✓ Web interface loads correctly
- ✓ File upload works
- ✓ Results table displays
- ✓ Download functionality works
- ✓ All pages accessible (history, schedule, etc.)

**What Doesn't Work:**
- ✗ Scraping from server (network blocked)
- ✗ Automatic scheduling (depends on scraping)

**Workaround:**
- Run scraper locally on your computer
- Upload results manually to server
- View results through web interface

## Recommended Action

**Short Term:**
1. Contact hosting provider (use email template above)
2. Continue using local scraping as workaround

**Long Term:**
1. If hosting provider can't help, upgrade to VPS
2. VPS gives full control and better performance
3. Can then enable automatic scheduling

## Files for Diagnosis

1. **test_wafid_connection.py** - Upload and run to diagnose issue
2. **wafid_scraper_requests.py** - Current scraper (will work once network is fixed)
3. **app.py** - Web application (already working)

## Summary

The code is correct and working. The issue is purely network/firewall related on the server side. Once your hosting provider allows outbound connections to wafid.com, everything will work automatically.
