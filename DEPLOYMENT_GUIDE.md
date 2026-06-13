# Resume Builder - Hosting & Deployment Guide

## 🚀 Complete Guide to Host Your Resume Builder on the Web

This guide provides step-by-step instructions to deploy your Resume Builder application to production and make it available to customers worldwide.

---

## 📋 DEPLOYMENT OPTIONS COMPARISON

| Option | Cost | Difficulty | Uptime | Scalability | Best For |
|--------|------|-----------|--------|-------------|----------|
| **Heroku** | $7/month (basic) | ⭐ Easy | 99.9% | Medium | Quick deployment, small projects |
| **DigitalOcean** | $4-6/month | ⭐⭐ Medium | 99.99% | High | Budget-friendly, reliable |
| **AWS** | ~$15/month | ⭐⭐⭐ Hard | 99.99%+ | Very High | Enterprise, high traffic |
| **PythonAnywhere** | Free-$60/month | ⭐ Easy | 99.9% | Low | Python-specific, simple |
| **Railway** | Pay-as-you-go | ⭐⭐ Medium | 99.9% | High | Modern, developer-friendly |
| **Render** | $7/month | ⭐⭐ Medium | 99.9% | Medium | Easy, free tier available |

---

## 🎯 QUICKEST OPTION: Deploy to Heroku (5 Minutes)

### Step 1: Create Heroku Account
1. Go to https://www.heroku.com
2. Click "Sign up"
3. Create free account with email
4. Verify email

### Step 2: Install Heroku CLI
```bash
# macOS with Homebrew
brew tap heroku/brew && brew install heroku

# Or download from https://devcenter.heroku.com/articles/heroku-cli
```

### Step 3: Login to Heroku
```bash
heroku login
# Opens browser to authenticate
```

### Step 4: Prepare Your Application

Create a file named `Procfile` in your project root:
```bash
cd /Users/anujsahu/Documents/Shanti_Elec_Elex/Resume\ Agent
```

Create `Procfile`:
```
web: gunicorn app:app
```

### Step 5: Install Production Dependencies
```bash
pip install gunicorn
pip freeze > requirements.txt
```

### Step 6: Create Heroku App
```bash
heroku create your-resume-builder
# or just: heroku create
# (Heroku assigns random name if not specified)
```

### Step 7: Push to Heroku
```bash
git push heroku main
```

### Step 8: Open Your App
```bash
heroku open
```

**Your app is now live! 🎉**

Example URL: `https://your-resume-builder.herokuapp.com`

---

## 💰 AFFORDABLE OPTION: DigitalOcean ($4-6/month)

### Step 1: Create DigitalOcean Account
1. Go to https://www.digitalocean.com
2. Sign up with email
3. Add payment method
4. Get $200 credit (with referral)

### Step 2: Create Droplet
1. Click "Create" → "Droplets"
2. Choose: **Ubuntu 22.04**
3. Select: **Basic** plan ($4-6/month)
4. Size: **512MB RAM / 1GB** (smallest works)
5. Choose region (closest to customers)
6. Add SSH key (follow their guide)
7. Click "Create Droplet"

### Step 3: Connect to Your Server
```bash
# Replace with your IP from DigitalOcean dashboard
ssh root@your_droplet_ip
```

### Step 4: Install Dependencies
```bash
# Update system
apt update && apt upgrade -y

# Install Python, pip, git
apt install -y python3 python3-pip git

# Install Gunicorn and Supervisor
pip install gunicorn
apt install -y supervisor
```

### Step 5: Clone Your Repository
```bash
cd /home
git clone https://github.com/anuju27/Resume-Builder.git
cd Resume-Builder
```

### Step 6: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 7: Configure Supervisor (Process Manager)

Create `/etc/supervisor/conf.d/resume-builder.conf`:
```ini
[program:resume-builder]
directory=/home/Resume-Builder
command=/usr/bin/gunicorn -w 4 -b 127.0.0.1:8000 app:app
autostart=true
autorestart=true
stderr_logfile=/var/log/resume-builder.err.log
stdout_logfile=/var/log/resume-builder.out.log
user=root
```

### Step 8: Start the Service
```bash
supervisorctl reread
supervisorctl update
supervisorctl start resume-builder
supervisorctl status
```

### Step 9: Install and Configure Nginx

```bash
apt install -y nginx
```

Create `/etc/nginx/sites-available/resume-builder`:
```nginx
server {
    listen 80;
    server_name your_domain_or_ip;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static/ {
        alias /home/Resume-Builder/static/;
    }
}
```

Enable the site:
```bash
ln -s /etc/nginx/sites-available/resume-builder /etc/nginx/sites-enabled/
nginx -t
systemctl restart nginx
```

### Step 10: Setup SSL (Free with Let's Encrypt)

```bash
apt install -y certbot python3-certbot-nginx
certbot --nginx -d your_domain.com
```

**Your app is now live with HTTPS! 🎉**

---

## 🌐 PROFESSIONAL OPTION: AWS (Best for Scale)

### Step 1: Create AWS Account
1. Go to https://aws.amazon.com
2. Create account with email
3. Add payment method
4. Verify phone number

### Step 2: Launch EC2 Instance

**Via AWS Console:**
1. Go to EC2 Dashboard
2. Click "Launch Instances"
3. Choose: **Ubuntu 22.04 LTS** (Free tier eligible)
4. Instance type: **t2.micro** (Free tier)
5. Storage: **20GB** (Free tier)
6. Create new Key Pair (save the `.pem` file)
7. Allow traffic: HTTP (80), HTTPS (443), SSH (22)
8. Launch instance

### Step 3: Connect to Instance
```bash
chmod 400 your-key.pem
ssh -i your-key.pem ec2-user@your-instance-ip
```

### Step 4: Install Software
```bash
# Update system
sudo yum update -y
sudo yum install -y python3 python3-pip git nginx supervisor

# Install Python dependencies
pip3 install gunicorn flask flask-cors
```

### Step 5: Clone and Setup
```bash
cd /home/ec2-user
git clone https://github.com/anuju27/Resume-Builder.git
cd Resume-Builder
pip3 install -r requirements.txt
```

### Step 6-10: Same as DigitalOcean
(Follow DigitalOcean steps 7-10 above for Supervisor, Nginx, and SSL)

---

## 🚀 MODERN OPTION: Railway.app (Pay-as-you-go)

### Step 1: Create Railway Account
1. Go to https://railway.app
2. Sign up with GitHub
3. Authorize Railway

### Step 2: Create New Project
1. Click "New Project"
2. Select "Deploy from GitHub"
3. Choose your Resume-Builder repository
4. Authorize connection

### Step 3: Configure Environment
1. Click "Add Service"
2. Select "GitHub Repo"
3. Configure:
   - Start command: `gunicorn app:app`
   - Port: `5000`

### Step 4: Deploy
1. Click "Deploy"
2. Watch deployment progress
3. Click "Open" to view

**Live in 2 minutes! 🎉**

---

## 📱 SIMPLE OPTION: PythonAnywhere (Python-Specific)

### Step 1: Create Account
1. Go to https://www.pythonanywhere.com
2. Sign up (free account available)

### Step 2: Upload Code
1. Click "Files"
2. Upload your Resume-Builder code
3. Or use Git integration

### Step 3: Create Web App
1. Click "Web"
2. Add new web app
3. Choose "Flask"
4. Select Python version (3.9+)

### Step 4: Configure
1. Edit WSGI file:
```python
import sys
sys.path.append('/home/your_username/Resume-Builder')

from app import app as application
```

2. Set "Python version" to 3.9+
3. Reload web app

**Live automatically! 🎉**

---

## 🌍 SETUP CUSTOM DOMAIN

### Step 1: Buy Domain
Options:
- **GoDaddy**: https://www.godaddy.com
- **Namecheap**: https://www.namecheap.com
- **Google Domains**: https://domains.google
- **Route53** (AWS)

### Step 2: Point Domain to Your Server

**If using Heroku:**
1. Go to Heroku app settings
2. Add domain: `your-app.herokuapp.com`
3. Get CNAME: `your-app.herokuapp.com.herokudns.com`
4. Add CNAME record to DNS

**If using DigitalOcean/AWS:**
1. Get your server's IP address
2. Go to domain registrar DNS settings
3. Add A record pointing to your IP:
   ```
   A record: @ (or your-subdomain) → your.server.ip
   CNAME record: www → yourdomain.com
   ```

### Step 3: Verify Domain Points Correctly
```bash
nslookup yourdomain.com
# Should return your server IP
```

---

## 🔒 SETUP HTTPS/SSL (Free with Let's Encrypt)

### For Heroku
Automatic - already HTTPS! ✅

### For DigitalOcean/AWS
Already covered in setup above - use Certbot ✅

### For Railway/PythonAnywhere
Automatic - already HTTPS! ✅

---

## 📊 MONITORING & MAINTENANCE

### Monitor Application Health
```bash
# Check logs (DigitalOcean/AWS)
tail -f /var/log/resume-builder.out.log
tail -f /var/log/resume-builder.err.log

# Check service status
supervisorctl status resume-builder

# Restart if needed
supervisorctl restart resume-builder
```

### Monitor Server Resources
```bash
# CPU and memory usage
top

# Disk space
df -h

# Network traffic
netstat -i
```

### Setup Error Alerts
Add to your Flask app (`app.py`):
```python
import logging

logging.basicConfig(
    filename='app.log',
    level=logging.ERROR,
    format='%(asctime)s %(levelname)s: %(message)s'
)

@app.errorhandler(500)
def internal_error(error):
    app.logger.error(f'Server Error: {error}')
    return 'Server error occurred', 500
```

---

## 🔧 PRODUCTION CHECKLIST

Before deploying:

- ✅ Test locally: `python3 app.py`
- ✅ Install dependencies: `pip install -r requirements.txt`
- ✅ Update `requirements.txt`: `pip freeze > requirements.txt`
- ✅ Create `Procfile` or startup script
- ✅ Set up CORS for your domain
- ✅ Add error handling logging
- ✅ Test with sample data
- ✅ Verify all API endpoints work
- ✅ Check responsiveness on mobile
- ✅ Test file uploads/downloads

---

## 💡 PRODUCTION OPTIMIZATION

### 1. Enable Caching (in `app.py`)
```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/api/sample/<level>')
@cache.cached(timeout=3600)
def get_sample_data(level):
    # Cached for 1 hour
    ...
```

### 2. Enable Compression
```bash
pip install Flask-Compress
```

Add to app:
```python
from flask_compress import Compress
Compress(app)
```

### 3. Limit Request Size
```python
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max
```

### 4. Add Rate Limiting
```bash
pip install Flask-Limiter
```

```python
from flask_limiter import Limiter

limiter = Limiter(app)

@app.route('/api/generate', methods=['POST'])
@limiter.limit("10 per hour")
def generate_resume():
    ...
```

### 5. Use Production Server
Don't use Flask development server!
Use Gunicorn with multiple workers:
```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

---

## 📦 DATABASE (Optional - for Persistence)

If you want to save resumes in database:

### Setup PostgreSQL
```bash
pip install psycopg2 flask-sqlalchemy
```

Add to `app.py`:
```python
from flask_sqlalchemy import SQLAlchemy

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://user:password@localhost/resumedb'
db = SQLAlchemy(app)

class Resume(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_email = db.Column(db.String(120), unique=True)
    resume_data = db.Column(db.JSON)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
```

---

## 🔐 SECURITY CHECKLIST

Before going live:

- ✅ Enable HTTPS/SSL
- ✅ Set CORS properly (only allow your domain)
- ✅ Validate all inputs
- ✅ Use environment variables for secrets
- ✅ Don't hardcode passwords
- ✅ Enable rate limiting
- ✅ Add logging for security events
- ✅ Keep dependencies updated
- ✅ Use strong session secrets
- ✅ Enable CSRF protection

### Set Environment Variables
```bash
# Create .env file
export FLASK_ENV=production
export SECRET_KEY=your-secret-key-here
export DATABASE_URL=postgresql://...

# Don't commit .env to GitHub!
echo ".env" >> .gitignore
```

Load in app:
```python
import os
from dotenv import load_dotenv

load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY')
```

---

## 💰 COST ESTIMATES

### Monthly Costs

| Service | Cost | Notes |
|---------|------|-------|
| **Heroku** | $7-50 | Dyno hours + add-ons |
| **DigitalOcean** | $4-6 | Droplet only (smallest tier) |
| **AWS** | $10-30 | EC2 + data transfer |
| **Railway** | $0-50+ | Pay-as-you-use |
| **PythonAnywhere** | $0-60 | Free-Premium plans |
| **Domain** | $10-12 | .com domain per year |
| **SSL/HTTPS** | $0 | Free with Let's Encrypt |
| **Total** | **$15-40/month** | Full production setup |

---

## 📈 SCALE TO HANDLE MORE CUSTOMERS

### Phase 1: Start Simple (1-100 users/month)
- Single server (DigitalOcean $4/month)
- Local file storage
- Monitoring with logs

### Phase 2: Scale Up (100-1000 users/month)
- Multiple servers (load balancer)
- Database (PostgreSQL)
- Redis caching
- CDN for static files

### Phase 3: Enterprise (1000+ users/month)
- Kubernetes cluster
- Managed database (AWS RDS)
- Elasticsearch for search
- S3 for file storage
- CloudFront CDN
- Auto-scaling

---

## 🎯 STEP-BY-STEP: DEPLOY TO HEROKU TODAY

**Total time: ~10 minutes**

### 1. Install Heroku CLI
```bash
brew tap heroku/brew && brew install heroku
```

### 2. Create Procfile
```bash
cd /Users/anujsahu/Documents/Shanti_Elec_Elex/Resume\ Agent
echo "web: gunicorn app:app" > Procfile
```

### 3. Install Gunicorn
```bash
pip install gunicorn
pip freeze > requirements.txt
```

### 4. Commit Changes
```bash
git add Procfile requirements.txt
git commit -m "Add Heroku deployment files"
git push origin main
```

### 5. Create Heroku App
```bash
heroku login
heroku create your-resume-builder
```

### 6. Deploy
```bash
git push heroku main
```

### 7. Open
```bash
heroku open
```

**Done! Your app is live! 🎉**

---

## 🚀 RECOMMENDED QUICK START PATH

**For beginners:**
1. ✅ Deploy to Heroku (simplest, free tier available)
2. Buy domain ($10/year)
3. Point domain to Heroku
4. Monitor and maintain

**For cost-conscious:**
1. Deploy to DigitalOcean ($4/month)
2. Buy domain ($10/year)
3. Setup SSL with Certbot (free)
4. Monitor with Supervisor

**For enterprise:**
1. Deploy to AWS with RDS
2. Setup CloudFront CDN
3. Enable auto-scaling
4. Use Route53 for DNS
5. Enterprise SSL certificate

---

## 📱 EXPOSE TO CUSTOMERS

### 1. Create Landing Page
Add to your domain:
- Marketing website
- Features list
- Pricing
- Contact form

### 2. Share URL
- Give customers link: `https://yourdomain.com`
- QR code for mobile
- Social media links

### 3. Monitor Usage
```bash
# View logs
heroku logs --tail

# Check dyno usage
heroku ps
```

### 4. Collect Feedback
- Add feedback form
- Email support
- GitHub issues
- Analytics (Google Analytics, Hotjar)

### 5. Plan Improvements
- Track feature requests
- Monitor performance
- Update regularly
- Maintain security

---

## 🎓 NEXT STEPS AFTER DEPLOYMENT

1. **Monitor Performance**
   - CPU, Memory, Disk usage
   - API response times
   - Error rates

2. **Backup Data**
   - Daily database backups
   - Code repository (GitHub ✅)
   - Configuration files

3. **Update Dependencies**
   - Monthly security updates
   - Framework upgrades
   - Bug fixes

4. **Add Features**
   - User authentication
   - Database storage
   - Email notifications
   - PDF export

5. **Marketing**
   - Social media
   - Blog posts
   - Documentation
   - Community feedback

---

## 🆘 TROUBLESHOOTING

### "Deployment failed"
```bash
heroku logs --tail
# See error messages
```

### "Port already in use"
```bash
lsof -i :5000
kill -9 <PID>
```

### "Static files not loading"
```python
# In app.py
app.config['STATIC_FOLDER'] = 'static'
app.static_folder = 'static'
```

### "Connection refused"
```bash
# Check if server is running
systemctl status resume-builder
supervisorctl status resume-builder
```

---

## 📞 SUPPORT RESOURCES

- **Heroku Docs**: https://devcenter.heroku.com
- **DigitalOcean Docs**: https://docs.digitalocean.com
- **AWS Docs**: https://docs.aws.amazon.com
- **Flask Docs**: https://flask.palletsprojects.com
- **GitHub**: https://github.com/anuju27/Resume-Builder

---

## ✅ DEPLOYMENT SUMMARY

Your Resume Builder is ready to deploy! Choose one:

1. **Easiest**: Heroku (10 minutes)
2. **Cheapest**: DigitalOcean ($4/month)
3. **Best Scale**: AWS
4. **Most Modern**: Railway

**Pick one and deploy today!** 🚀

---

**Resume Builder Deployment Guide | Production Ready | June 13, 2026**
