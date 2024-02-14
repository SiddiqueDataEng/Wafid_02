# WAFID Deployment - Quick Start Guide

Choose your deployment method below and follow the steps.

---

## 🚀 Quick Deployment Options

### 1. **Local Network (Easiest - 5 minutes)**
For small team, internal use only

```bash
# Edit app.py - change last line to:
app.run(debug=False, host='0.0.0.0', port=5000)

# Run
python app.py

# Access from any device on network:
http://YOUR_COMPUTER_IP:5000
```

**Find your IP:**
```cmd
ipconfig
```
Look for "IPv4 Address" (e.g., 192.168.1.100)

---

### 2. **Docker (Recommended - 10 minutes)**
For consistent deployment anywhere

#### Prerequisites
- Install Docker: https://www.docker.com/products/docker-desktop

#### Deploy

```bash
# Build image
docker build -t wafid .

# Run container
docker run -p 5000:5000 \
  -v $(pwd)/uploads:/app/uploads \
  -v $(pwd)/results:/app/results \
  -v $(pwd)/data:/app/data \
  wafid

# Or use docker-compose (easier)
docker-compose up -d

# Access
http://localhost:5000

# View logs
docker logs wafid-medical-checker

# Stop
docker-compose down
```

---

### 3. **Heroku (Cloud - 15 minutes)**
Free tier available, auto-scales

#### Prerequisites
- Heroku account: https://www.heroku.com
- Heroku CLI installed

#### Deploy

```bash
# Login
heroku login

# Create app
heroku create your-app-name

# Deploy
git push heroku main

# View logs
heroku logs --tail

# Access
https://your-app-name.herokuapp.com
```

**Note**: Free tier sleeps after 30 min inactivity

---

### 4. **DigitalOcean VPS (Production - 30 minutes)**
$4-12/month, always running

#### Prerequisites
- DigitalOcean account: https://www.digitalocean.com
- SSH client

#### Deploy

```bash
# SSH into droplet
ssh root@YOUR_DROPLET_IP

# Install dependencies
apt update && apt upgrade -y
apt install python3 python3-pip python3-venv nginx chromium-browser -y

# Clone project
cd /var/www
git clone https://github.com/SiddiqueDataEng/Wafid.git wafid
cd wafid

# Setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn

# Create service file
sudo nano /etc/systemd/system/wafid.service
```

Paste this in the service file:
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

```bash
# Start service
sudo systemctl start wafid
sudo systemctl enable wafid

# Configure Nginx
sudo nano /etc/nginx/sites-available/wafid
```

Paste this in Nginx config:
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

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/wafid /etc/nginx/sites-enabled/
sudo systemctl restart nginx

# Access
http://your_domain.com
```

---

### 5. **PythonAnywhere (Beginner-Friendly - 20 minutes)**
$5/month, no server management

#### Prerequisites
- PythonAnywhere account: https://www.pythonanywhere.com

#### Deploy

1. **Upload Files**
   - Go to "Files" tab
   - Create folder: `/home/username/wafid`
   - Upload all project files

2. **Create Virtual Environment**
   - Go to "Bash" console
   ```bash
   cd /home/username/wafid
   mkvirtualenv --python=/usr/bin/python3.8 wafid
   pip install -r requirements.txt
   ```

3. **Configure Web App**
   - Go to "Web" tab
   - Click "Add a new web app"
   - Choose "Manual configuration" → Python 3.8
   - Set source code: `/home/username/wafid`

4. **Edit WSGI File**
   - In Web tab, edit WSGI configuration:
   ```python
   import sys
   path = '/home/username/wafid'
   if path not in sys.path:
       sys.path.append(path)
   from app import app as application
   ```

5. **Reload**
   - Click "Reload" button

6. **Access**
   ```
   https://username.pythonanywhere.com
   ```

---

### 6. **AWS EC2 (Enterprise - 45 minutes)**
$5-20/month, highly scalable

#### Prerequisites
- AWS account: https://aws.amazon.com
- EC2 instance running Ubuntu 20.04

#### Deploy

```bash
# SSH into instance
ssh -i your-key.pem ubuntu@YOUR_INSTANCE_IP

# Install dependencies
sudo apt update && sudo apt upgrade -y
sudo apt install python3 python3-pip python3-venv nginx chromium-browser -y

# Clone and setup (same as DigitalOcean steps above)
```

---

## 📊 Comparison Table

| Method | Cost | Setup Time | Uptime | Best For |
|--------|------|-----------|--------|----------|
| Local Network | Free | 5 min | While running | Small team |
| Docker | Free | 10 min | 24/7 | Development |
| Heroku | Free-$7 | 15 min | 95% | Quick cloud |
| PythonAnywhere | Free-$5 | 20 min | 99% | Beginners |
| DigitalOcean | $4-12 | 30 min | 99.9% | Production |
| AWS EC2 | $5-20 | 45 min | 99.99% | Enterprise |

---

## ✅ Post-Deployment Checklist

After deployment, verify:

- [ ] Application loads at correct URL
- [ ] Dashboard shows statistics
- [ ] File upload works
- [ ] Text paste works
- [ ] Processing completes
- [ ] Results download works
- [ ] Schedule page accessible
- [ ] History page shows records
- [ ] No error messages in logs

---

## 🔒 Security Checklist

For production deployment:

- [ ] Change `SECRET_KEY` in app.py
- [ ] Set `debug=False`
- [ ] Use HTTPS (SSL certificate)
- [ ] Configure firewall rules
- [ ] Setup regular backups
- [ ] Monitor logs
- [ ] Use strong passwords
- [ ] Enable rate limiting

---

## 🆘 Troubleshooting

### Port Already in Use
```bash
# Find process using port 5000
lsof -i :5000

# Kill it
kill -9 <PID>
```

### Chrome Driver Error
```bash
# Install Chrome
apt install chromium-browser -y
```

### Permission Denied
```bash
# Fix permissions
chmod -R 755 /var/www/wafid
chown -R www-data:www-data /var/www/wafid
```

### Out of Memory
```bash
# Reduce workers
gunicorn --workers 2 --bind 0.0.0.0:5000 app:app
```

### Application Won't Start
```bash
# Check logs
tail -f /var/www/wafid/logs/wafid.log

# Test locally
python app.py
```

---

## 📞 Support

- **GitHub**: https://github.com/SiddiqueDataEng/Wafid
- **Documentation**: See DEPLOYMENT_GUIDE.md for detailed info
- **Issues**: Check GitHub issues

---

## 🎯 Recommended Path

**For Most Users:**
1. Start with **Local Network** for testing
2. Move to **Docker** for consistency
3. Deploy to **DigitalOcean** for production

**For Beginners:**
1. Use **PythonAnywhere** (easiest)
2. No server management needed
3. Automatic backups

**For Enterprise:**
1. Use **AWS EC2** or **Azure**
2. Auto-scaling
3. Advanced monitoring

---

**Quick Start Version**: 1.0  
**Last Updated**: February 2026

