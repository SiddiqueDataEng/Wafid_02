# WAFID Medical Status Checker - Deployment Guide

## 📋 Table of Contents
1. [Deployment Overview](#deployment-overview)
2. [Local Network Deployment](#local-network-deployment)
3. [Cloud Deployment Options](#cloud-deployment-options)
4. [Production Setup](#production-setup)
5. [Security Considerations](#security-considerations)
6. [Monitoring & Maintenance](#monitoring--maintenance)

---

## Deployment Overview

### Deployment Options

| Option | Difficulty | Cost | Best For |
|--------|-----------|------|----------|
| **Local Network** | Easy | Free | Small team, internal use |
| **Heroku** | Easy | Free-$7/month | Quick cloud deployment |
| **PythonAnywhere** | Easy | Free-$5/month | Beginner-friendly |
| **AWS EC2** | Medium | $5-20/month | Scalable, professional |
| **DigitalOcean** | Medium | $4-12/month | Simple VPS |
| **Azure** | Medium | $10-50/month | Enterprise |
| **Docker** | Medium | Varies | Containerized deployment |

### Application Requirements

- **Python**: 3.7.17+
- **Memory**: 512MB minimum (1GB recommended)
- **Storage**: 1GB for data/results
- **Browser**: Chrome (for Selenium scraping)
- **Internet**: Required for WAFID website access

---

## Local Network Deployment

### Option 1: Windows Network Share

**Best for**: Small office, internal team

#### Step 1: Configure Flask for Network Access

Edit `app.py`:
```python
if __name__ == '__main__':
    # Change from localhost to 0.0.0.0
    app.run(debug=False, host='0.0.0.0', port=5000)
```

#### Step 2: Find Your Computer's IP

```cmd
ipconfig
```

Look for "IPv4 Address" (e.g., 192.168.1.100)

#### Step 3: Start Application

```cmd
python app.py
```

#### Step 4: Access from Other Devices

On any device on the same network:
```
http://192.168.1.100:5000
```

#### Step 5: Create Batch File for Easy Startup

Create `start_network.bat`:
```batch
@echo off
echo Starting WAFID Medical Checker...
echo.
echo Access from other devices at:
echo http://%COMPUTERNAME%:5000
echo.
python app.py
pause
```

### Option 2: Windows Service (Always Running)

**Best for**: Server that runs 24/7

#### Step 1: Install NSSM

Download from: https://nssm.cc/download

Extract to: `C:\nssm\`

#### Step 2: Create Service

```cmd
cd C:\nssm\win64
nssm install WafidChecker "C:\Python\python.exe" "C:\WafidChecker\app.py"
```

#### Step 3: Configure Service

```cmd
nssm set WafidChecker AppDirectory "C:\WafidChecker"
nssm set WafidChecker AppStdout "C:\WafidChecker\logs\output.log"
nssm set WafidChecker AppStderr "C:\WafidChecker\logs\error.log"
```

#### Step 4: Start Service

```cmd
nssm start WafidChecker
```

#### Step 5: Verify Service

```cmd
nssm status WafidChecker
```

#### Useful Commands

```cmd
# Stop service
nssm stop WafidChecker

# Remove service
nssm remove WafidChecker confirm

# View logs
type C:\WafidChecker\logs\output.log
```

---

## Cloud Deployment Options

### Option 1: Heroku (Easiest)

**Cost**: Free tier available, $7/month for production  
**Setup Time**: 15 minutes

#### Step 1: Create Heroku Account

1. Go to https://www.heroku.com
2. Sign up (free account)
3. Verify email

#### Step 2: Install Heroku CLI

Download from: https://devcenter.heroku.com/articles/heroku-cli

#### Step 3: Create Procfile

Create file `Procfile` (no extension):
```
web: gunicorn app:app
```

#### Step 4: Update requirements.txt

Add gunicorn:
```
Flask>=2.0.0,<3.0.0
pandas>=1.1.0,<2.0.0
selenium>=3.141.0,<4.0.0
webdriver-manager>=3.8.0
openpyxl>=3.0.0,<4.0.0
schedule>=1.1.0
Werkzeug>=2.0.0,<3.0.0
gunicorn>=20.1.0
```

#### Step 5: Modify app.py

Change the last line:
```python
if __name__ == '__main__':
    config = load_config()
    if config.get('schedule_enabled'):
        start_scheduler()
    
    # For Heroku
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
```

#### Step 6: Deploy

```bash
# Login to Heroku
heroku login

# Create app
heroku create your-app-name

# Deploy
git push heroku main

# View logs
heroku logs --tail
```

#### Step 7: Access Application

```
https://your-app-name.herokuapp.com
```

#### Important Notes

- Free tier sleeps after 30 minutes of inactivity
- Selenium/Chrome may have issues on Heroku
- Consider paid tier for production

### Option 2: PythonAnywhere (Beginner-Friendly)

**Cost**: Free tier available, $5/month for production  
**Setup Time**: 20 minutes

#### Step 1: Create Account

1. Go to https://www.pythonanywhere.com
2. Sign up (free account)
3. Verify email

#### Step 2: Upload Files

1. Go to "Files" tab
2. Create folder: `/home/username/wafid`
3. Upload all project files

#### Step 3: Create Virtual Environment

In "Bash" console:
```bash
cd /home/username/wafid
mkvirtualenv --python=/usr/bin/python3.8 wafid
pip install -r requirements.txt
```

#### Step 4: Configure Web App

1. Go to "Web" tab
2. Click "Add a new web app"
3. Choose "Manual configuration"
4. Select Python 3.8
5. Set source code to: `/home/username/wafid`

#### Step 5: Edit WSGI File

In Web tab, edit WSGI configuration:
```python
import sys
path = '/home/username/wafid'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

#### Step 6: Reload Web App

Click "Reload" button

#### Step 7: Access Application

```
https://username.pythonanywhere.com
```

### Option 3: DigitalOcean (VPS)

**Cost**: $4-12/month  
**Setup Time**: 30 minutes

#### Step 1: Create Droplet

1. Go to https://www.digitalocean.com
2. Create account
3. Create new Droplet:
   - OS: Ubuntu 20.04
   - Size: $4/month (512MB RAM)
   - Region: Closest to you

#### Step 2: SSH into Droplet

```bash
ssh root@your_droplet_ip
```

#### Step 3: Install Dependencies

```bash
# Update system
apt update && apt upgrade -y

# Install Python and pip
apt install python3 python3-pip python3-venv -y

# Install Chrome
apt install chromium-browser -y

# Install Nginx
apt install nginx -y
```

#### Step 4: Clone Project

```bash
cd /var/www
git clone https://github.com/SiddiqueDataEng/Wafid.git wafid
cd wafid
```

#### Step 5: Setup Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

#### Step 6: Create Systemd Service

Create `/etc/systemd/system/wafid.service`:
```ini
[Unit]
Description=WAFID Medical Checker
After=network.target

[Service]
User=www-data
WorkingDirectory=/var/www/wafid
Environment="PATH=/var/www/wafid/venv/bin"
ExecStart=/var/www/wafid/venv/bin/gunicorn --workers 3 --bind 127.0.0.1:5000 app:app
Restart=always

[Install]
WantedBy=multi-user.target
```

#### Step 7: Configure Nginx

Create `/etc/nginx/sites-available/wafid`:
```nginx
server {
    listen 80;
    server_name your_domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static {
        alias /var/www/wafid/static;
    }
}
```

#### Step 8: Enable and Start Services

```bash
# Enable Nginx site
ln -s /etc/nginx/sites-available/wafid /etc/nginx/sites-enabled/

# Start services
systemctl start wafid
systemctl enable wafid
systemctl restart nginx
```

#### Step 9: Access Application

```
http://your_domain.com
```

---

## Production Setup

### Production Configuration

#### 1. Update app.py for Production

```python
if __name__ == '__main__':
    config = load_config()
    if config.get('schedule_enabled'):
        start_scheduler()
    
    # Production settings
    app.run(
        debug=False,  # Disable debug mode
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)),
        threaded=True
    )
```

#### 2. Use Production WSGI Server

Instead of Flask's development server, use Gunicorn:

```bash
pip install gunicorn
gunicorn --workers 4 --bind 0.0.0.0:5000 app:app
```

#### 3. Setup Reverse Proxy (Nginx)

```nginx
upstream wafid {
    server 127.0.0.1:5000;
}

server {
    listen 80;
    server_name your_domain.com;
    client_max_body_size 16M;

    location / {
        proxy_pass http://wafid;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static {
        alias /var/www/wafid/static;
        expires 30d;
    }
}
```

#### 4. Enable HTTPS (SSL)

Using Let's Encrypt (free):

```bash
apt install certbot python3-certbot-nginx -y
certbot --nginx -d your_domain.com
```

#### 5. Setup Logging

Create `logging_config.py`:
```python
import logging
from logging.handlers import RotatingFileHandler

def setup_logging(app):
    if not app.debug:
        file_handler = RotatingFileHandler(
            'logs/wafid.log',
            maxBytes=10240000,
            backupCount=10
        )
        file_handler.setFormatter(logging.Formatter(
            '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
        ))
        file_handler.setLevel(logging.INFO)
        app.logger.addHandler(file_handler)
        app.logger.setLevel(logging.INFO)
        app.logger.info('WAFID Medical Checker startup')
```

In `app.py`:
```python
from logging_config import setup_logging

setup_logging(app)
```

---

## Security Considerations

### 1. Environment Variables

Create `.env` file:
```
FLASK_ENV=production
SECRET_KEY=your-very-secure-random-key-here
DEBUG=False
```

Update `app.py`:
```python
import os
from dotenv import load_dotenv

load_dotenv()

app.secret_key = os.getenv('SECRET_KEY', 'default-key')
app.debug = os.getenv('DEBUG', False)
```

### 2. Input Validation

Already implemented in upload endpoints, but ensure:
- File size limits (16MB)
- File type validation
- Passport number format validation

### 3. Rate Limiting

Add to `requirements.txt`:
```
Flask-Limiter>=3.0.0
```

In `app.py`:
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route('/api/process', methods=['POST'])
@limiter.limit("10 per hour")
def process_records():
    # ... existing code
```

### 4. CORS Configuration

Add to `requirements.txt`:
```
Flask-CORS>=3.0.10
```

In `app.py`:
```python
from flask_cors import CORS

CORS(app, resources={
    r"/api/*": {
        "origins": ["localhost", "your_domain.com"],
        "methods": ["GET", "POST", "DELETE"]
    }
})
```

### 5. Database Security

- Store sensitive data in environment variables
- Use encrypted connections
- Regular backups of `data/` folder

### 6. Firewall Rules

```bash
# Allow only necessary ports
ufw allow 22/tcp    # SSH
ufw allow 80/tcp    # HTTP
ufw allow 443/tcp   # HTTPS
ufw enable
```

---

## Monitoring & Maintenance

### 1. Health Check Endpoint

Add to `app.py`:
```python
@app.route('/health')
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    })
```

### 2. Automated Backups

Create `backup.sh`:
```bash
#!/bin/bash
BACKUP_DIR="/backups/wafid"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# Backup data folder
tar -czf $BACKUP_DIR/data_$DATE.tar.gz /var/www/wafid/data/

# Backup results folder
tar -czf $BACKUP_DIR/results_$DATE.tar.gz /var/www/wafid/results/

# Keep only last 7 days
find $BACKUP_DIR -name "*.tar.gz" -mtime +7 -delete

echo "Backup completed: $DATE"
```

Schedule with cron:
```bash
# Run daily at 2 AM
0 2 * * * /var/www/wafid/backup.sh
```

### 3. Monitoring Logs

```bash
# View real-time logs
tail -f /var/www/wafid/logs/wafid.log

# Check for errors
grep ERROR /var/www/wafid/logs/wafid.log

# Monitor system resources
top
```

### 4. Restart on Failure

Systemd automatically restarts on failure (configured in service file)

### 5. Performance Monitoring

Monitor these metrics:
- Response time (target: <2 seconds)
- CPU usage (target: <50%)
- Memory usage (target: <500MB)
- Disk space (maintain >20% free)

---

## Deployment Checklist

### Pre-Deployment

- [ ] All tests pass locally
- [ ] Environment variables configured
- [ ] Database backups setup
- [ ] SSL certificate ready (if HTTPS)
- [ ] Domain name configured
- [ ] Firewall rules configured

### Deployment

- [ ] Code deployed to server
- [ ] Dependencies installed
- [ ] Virtual environment created
- [ ] Database initialized
- [ ] Static files collected
- [ ] Service started
- [ ] Health check passes

### Post-Deployment

- [ ] Application accessible
- [ ] All pages load correctly
- [ ] File upload works
- [ ] Processing works
- [ ] Results download works
- [ ] Logs monitored
- [ ] Backups running

---

## Quick Deployment Commands

### Local Network
```bash
python app.py
# Access at http://YOUR_IP:5000
```

### Production (Gunicorn + Nginx)
```bash
gunicorn --workers 4 --bind 0.0.0.0:5000 app:app
```

### Docker
```bash
docker build -t wafid .
docker run -p 5000:5000 wafid
```

### Systemd Service
```bash
systemctl start wafid
systemctl status wafid
systemctl logs -u wafid -f
```

---

## Troubleshooting Deployment

### Issue: Port Already in Use
```bash
# Find process
lsof -i :5000

# Kill process
kill -9 <PID>
```

### Issue: Chrome Driver Not Found
```bash
# Install Chrome
apt install chromium-browser -y

# Or use headless mode in wafid_scraper.py
options.add_argument('--headless')
```

### Issue: Permission Denied
```bash
# Fix permissions
chmod -R 755 /var/www/wafid
chown -R www-data:www-data /var/www/wafid
```

### Issue: Out of Memory
```bash
# Reduce worker count
gunicorn --workers 2 --bind 0.0.0.0:5000 app:app

# Or increase swap
fallocate -l 2G /swapfile
chmod 600 /swapfile
mkswap /swapfile
swapon /swapfile
```

---

## Support & Resources

- **GitHub**: https://github.com/SiddiqueDataEng/Wafid
- **Documentation**: See README.md, USER_GUIDE.md
- **Issues**: Check GitHub issues section

---

**Deployment Guide Version**: 1.0  
**Last Updated**: February 2026  
**Status**: Production Ready

