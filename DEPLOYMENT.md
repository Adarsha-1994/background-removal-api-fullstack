# 🚀 Deployment Guide

## Quick Deploy Options

### 1. Railway (Recommended - Easiest)

**Cost:** Free tier available, then $5/month

**Steps:**
1. Go to [railway.app](https://railway.app)
2. Click "Start a New Project"
3. Connect your GitHub repo
4. Railway auto-detects Python and deploys
5. Add environment variables in dashboard
6. Your API is live! 🎉

**Environment Variables to set:**
```
STRIPE_SECRET_KEY=sk_test_your_key
STRIPE_PUBLISHABLE_KEY=pk_test_your_key
```

---

### 2. Render

**Cost:** Free tier available

**Steps:**
1. Go to [render.com](https://render.com)
2. New Web Service → Connect GitHub
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `python main.py`
5. Add environment variables
6. Deploy!

---

### 3. Fly.io

**Cost:** Free allowance, then pay-as-you-go

```bash
# Install flyctl
curl -L https://fly.io/install.sh | sh

# Login
flyctl auth login

# Launch app
flyctl launch

# Deploy
flyctl deploy
```

---

### 4. DigitalOcean App Platform

**Cost:** Starting at $5/month

1. Create new app
2. Link GitHub repo
3. Select Python
4. Auto-detected build
5. Deploy

---

### 5. Heroku

**Cost:** $7/month (no free tier anymore)

```bash
# Install Heroku CLI
# Then:
heroku login
heroku create your-bg-removal-api
git push heroku main
```

---

### 6. AWS (Advanced)

**For scalability at 1000+ users**

Use AWS Elastic Beanstalk or ECS:

```bash
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p python-3.11 bg-removal-api

# Create environment
eb create bg-removal-prod

# Deploy
eb deploy
```

---

### 7. Google Cloud Run

**Cost:** Free tier (2M requests/month)

```bash
# Build container
gcloud builds submit --tag gcr.io/PROJECT_ID/bg-removal-api

# Deploy
gcloud run deploy --image gcr.io/PROJECT_ID/bg-removal-api --platform managed
```

---

## 🔒 Production Checklist

Before going live:

- [ ] Add HTTPS (Railway/Render do this automatically)
- [ ] Set up proper environment variables
- [ ] Switch from SQLite to PostgreSQL
- [ ] Add monitoring (Sentry, LogRocket)
- [ ] Set up Stripe webhook for payments
- [ ] Add rate limiting (already built-in)
- [ ] Create backup strategy for database
- [ ] Add CDN for static assets (if any)
- [ ] Set up domain name
- [ ] Configure CORS for your frontend domain

---

## 💾 Database Migration (SQLite → PostgreSQL)

**Why:** SQLite is file-based. For production, use PostgreSQL.

**How:**

1. Add PostgreSQL to requirements.txt:
```txt
psycopg2-binary==2.9.9
```

2. Update connection in main.py:
```python
from sqlalchemy import create_engine
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///api_usage.db")
engine = create_engine(DATABASE_URL)
```

3. Railway/Render provide PostgreSQL addon for free

---

## 🌐 Custom Domain Setup

### Railway:
1. Settings → Domains
2. Add custom domain
3. Update DNS records (they provide instructions)

### Render:
1. Settings → Custom Domains
2. Add domain
3. Point CNAME to Render

---

## 📊 Monitoring Setup

### 1. Sentry (Error Tracking)

```bash
pip install sentry-sdk[fastapi]
```

```python
import sentry_sdk
sentry_sdk.init(dsn="your-sentry-dsn")
```

### 2. Uptime Monitoring

Use:
- UptimeRobot (free)
- Pingdom
- Better Uptime

Ping your `/health` endpoint every 5 minutes

---

## 💳 Stripe Integration (Next Step)

1. Create Stripe account
2. Get API keys from dashboard
3. Add webhook endpoint: `/webhook/stripe`
4. Handle subscription events
5. Update tier in database on payment

---

## 🚦 Traffic Estimates & Costs

| Users | Requests/Month | Hosting | Total Cost |
|-------|----------------|---------|------------|
| 100 | 5,000 | Railway Free | $0 |
| 500 | 25,000 | Railway $5 | $5/month |
| 2,000 | 100,000 | Railway $20 | $20/month |
| 10,000 | 500,000 | AWS/GCP $50-100 | $50-100/month |

---

## ⚡ Performance Tips

1. **Add Redis caching** for repeated images
2. **Use CDN** (Cloudflare) for image delivery
3. **Optimize AI model** - use quantized version
4. **Enable gzip compression**
5. **Use async/await** everywhere (already done!)

---

## 🔐 Security Hardening

```python
# Add to main.py
from fastapi.middleware.trustedhost import TrustedHostMiddleware

app.add_middleware(
    TrustedHostMiddleware, 
    allowed_hosts=["yourdomain.com", "*.yourdomain.com"]
)
```

---

## 📈 Scaling Strategy

**Phase 1 (0-1000 users):**
- Railway/Render single instance
- SQLite → PostgreSQL
- No caching needed

**Phase 2 (1000-10,000 users):**
- Add Redis caching
- Horizontal scaling (2-3 instances)
- CDN for images
- Database read replicas

**Phase 3 (10,000+ users):**
- Kubernetes/ECS
- Multi-region deployment
- Separate AI processing workers
- Queue system (RabbitMQ/SQS)

---

## 🎯 Recommended First Deploy

**Railway** because:
- ✅ Zero config
- ✅ Free tier
- ✅ Auto SSL
- ✅ GitHub integration
- ✅ Free PostgreSQL addon
- ✅ Logs & monitoring included

**Deploy now:** [railway.app/new](https://railway.app/new)

---

Need help with deployment? Check the Railway/Render docs or ask me!
