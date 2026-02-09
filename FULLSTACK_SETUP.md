# 🚀 Full-Stack Setup Guide

Complete guide for deploying your Background Removal API with frontend and payments.

## 📦 What You Have

### Backend (FastAPI)
- ✅ Background removal API
- ✅ API key management
- ✅ Usage tracking & rate limiting
- ✅ Stripe payment integration
- ✅ Multi-tier pricing

### Frontend (HTML/CSS/JS)
- ✅ Beautiful landing page
- ✅ Live demo interface
- ✅ Pricing page
- ✅ Code examples
- ✅ Stripe checkout integration

---

## 🛠️ Local Setup

### 1. Install Dependencies

```bash
cd background-removal-api
pip install -r requirements.txt
```

### 2. Set Up Stripe (Optional but recommended)

1. Create account at [stripe.com](https://stripe.com)
2. Get your keys from Dashboard
3. Create products and prices:
   - Starter: $19/month
   - Pro: $49/month  
   - Enterprise: $199/month
4. Copy Price IDs from Stripe Dashboard

### 3. Configure Environment Variables

Update `.env` file:

```bash
# Stripe Keys (from stripe.com/dashboard)
STRIPE_SECRET_KEY=sk_test_51...your_secret_key
STRIPE_PUBLISHABLE_KEY=pk_test_51...your_publishable_key

# Stripe Price IDs (from your products)
STRIPE_PRICE_STARTER=price_1...starter_id
STRIPE_PRICE_PRO=price_1...pro_id
STRIPE_PRICE_ENTERPRISE=price_1...enterprise_id

# Stripe Webhook Secret (after creating webhook)
STRIPE_WEBHOOK_SECRET=whsec_...your_webhook_secret

# API Settings
API_HOST=0.0.0.0
API_PORT=8000
```

### 4. Update Frontend

Edit `frontend/index.html` line 1178:

```javascript
// Replace with your actual Stripe publishable key
const stripe = Stripe('pk_test_YOUR_ACTUAL_KEY_HERE');
```

### 5. Run Locally

```bash
python main.py
```

Visit: `http://localhost:8000`

---

## 🌐 Deploy to Render (FREE)

### Step 1: Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Full-stack background removal API"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/background-removal-api.git
git push -u origin main
```

### Step 2: Deploy Backend

1. Go to [render.com](https://render.com)
2. Click "New Web Service"
3. Connect your GitHub repo
4. Settings:
   - **Name:** `background-removal-api`
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python main.py`
   - **Plan:** Free

5. Add Environment Variables:
   - Click "Environment"
   - Add all your Stripe keys
   - Click "Save Changes"

6. Click "Create Web Service"

**Your API is now live!** 🎉

You'll get a URL like: `https://background-removal-api.onrender.com`

### Step 3: Update Frontend URLs

After deployment, update `frontend/index.html`:

1. Replace all API URLs:
   - Change `https://api.removebg.dev` 
   - To your Render URL: `https://your-app.onrender.com`

2. Update success/cancel URLs in checkout function:
   ```javascript
   successUrl: 'https://your-app.onrender.com/success',
   cancelUrl: 'https://your-app.onrender.com/cancel'
   ```

3. Commit and push:
   ```bash
   git add .
   git commit -m "Update API URLs"
   git push
   ```

Render will auto-redeploy!

---

## 💳 Set Up Stripe Webhooks

### 1. Create Webhook in Stripe

1. Go to [stripe.com/dashboard](https://dashboard.stripe.com)
2. Developers → Webhooks
3. Click "Add endpoint"
4. Endpoint URL: `https://your-app.onrender.com/payments/webhook`
5. Select events:
   - `checkout.session.completed`
   - `customer.subscription.updated`
   - `customer.subscription.deleted`
   - `invoice.payment_succeeded`
   - `invoice.payment_failed`
6. Click "Add endpoint"

### 2. Get Webhook Secret

1. Click on your new webhook
2. Click "Reveal" under "Signing secret"
3. Copy the `whsec_...` value

### 3. Add to Environment Variables

In Render dashboard:
1. Go to your service
2. Environment tab
3. Add: `STRIPE_WEBHOOK_SECRET=whsec_...`
4. Save (auto-redeploys)

---

## ✅ Testing the Full Stack

### Test Frontend

1. Visit your Render URL
2. Click "Try Free Demo"
3. Upload an image
4. See background removal in action

### Test API

```bash
# Create API key
curl -X POST "https://your-app.onrender.com/create-key?tier=free"

# Test background removal
curl -X POST "https://your-app.onrender.com/remove-bg" \
  -H "X-API-Key: bgr_your_key_here" \
  -F "file=@test_image.jpg" \
  --output result.png
```

### Test Payments

1. Visit pricing section
2. Click "Subscribe Now" on Starter plan
3. Use test card: `4242 4242 4242 4242`
4. Expiry: Any future date
5. CVC: Any 3 digits
6. ZIP: Any 5 digits
7. Complete checkout

Check Stripe Dashboard → Customers to see the subscription!

---

## 🎨 Customization

### Update Branding

Edit `frontend/index.html`:

1. **Logo/Name** (line 41):
   ```html
   <div class="logo">YourBrandName</div>
   ```

2. **Colors** (lines 18-30):
   ```css
   :root {
       --primary: #FF6B35;  /* Your brand color */
       --secondary: #4ECDC4;  /* Accent color */
   }
   ```

3. **Hero Text** (lines 350-360):
   ```html
   <h1>Your Unique Headline</h1>
   <p>Your compelling value proposition</p>
   ```

### Add Custom Domain

In Render:
1. Settings → Custom Domains
2. Add your domain
3. Update DNS records (Render provides instructions)

---

## 📊 Monitor Your App

### View Logs

In Render dashboard:
- Click "Logs" tab
- See real-time API calls
- Debug errors

### Check Database

```bash
# SSH into Render (if needed)
# Or download api_usage.db locally to inspect with:
sqlite3 api_usage.db
SELECT * FROM api_keys;
SELECT * FROM usage;
```

### Stripe Dashboard

Monitor:
- Subscriptions
- Revenue
- Failed payments
- Customer lifetime value

---

## 🚀 Going to Production

### 1. Database Upgrade

Switch from SQLite to PostgreSQL:

In Render:
1. Create new PostgreSQL database (free)
2. Add env var: `DATABASE_URL=postgres://...`
3. Update `main.py` to use PostgreSQL

### 2. Add Monitoring

Add Sentry for error tracking:

```bash
pip install sentry-sdk
```

In `main.py`:
```python
import sentry_sdk
sentry_sdk.init(dsn="your-sentry-dsn")
```

### 3. Enable SSL

Render provides free SSL automatically! ✅

### 4. Set Up Email

For transactional emails (receipts, alerts):
- Use SendGrid (free tier)
- Or Resend
- Or Amazon SES

---

## 💰 Revenue Checklist

Before launching:

- [ ] Test all payment flows
- [ ] Verify webhook events
- [ ] Test subscription upgrades/downgrades
- [ ] Test cancellation flow
- [ ] Set up tax collection (if required)
- [ ] Add terms of service
- [ ] Add privacy policy
- [ ] Add refund policy
- [ ] Set up customer support email
- [ ] Test with real card (start with $1)

---

## 🎯 Launch Checklist

- [ ] API is live and responding
- [ ] Frontend loads correctly
- [ ] Demo works
- [ ] Stripe checkout works
- [ ] Webhooks are receiving events
- [ ] API keys are being created
- [ ] Usage tracking works
- [ ] Rate limiting works
- [ ] Custom domain (optional)
- [ ] Analytics set up (Google Analytics, etc.)

---

## 🆘 Troubleshooting

### Frontend not loading
- Check Render logs
- Verify `frontend/` directory exists
- Make sure `FileResponse` import is present

### Stripe checkout fails
- Verify publishable key in `index.html`
- Check webhook secret is correct
- Enable test mode in Stripe
- Check browser console for errors

### API returns 500 error
- Check Render logs
- Verify all dependencies installed
- Check environment variables

### Images not processing
- Verify `rembg` is installed
- Check file size limits
- Ensure GPU support (may need paid tier)

---

## 📈 Next Steps

1. **Launch** on ProductHunt
2. **Share** on Reddit, Twitter, IndieHackers
3. **Write** blog posts for SEO
4. **Create** video tutorials
5. **Monitor** metrics and iterate

---

## 🎉 You're Ready!

Your full-stack SaaS is deployed and ready to make money!

**Live Demo:** `https://your-app.onrender.com`
**API Docs:** `https://your-app.onrender.com/docs`
**Stripe Dashboard:** `https://dashboard.stripe.com`

Start marketing and get your first customers! 🚀

Need help? Check:
- Render Docs: [render.com/docs](https://render.com/docs)
- Stripe Docs: [stripe.com/docs](https://stripe.com/docs)
- FastAPI Docs: [fastapi.tiangolo.com](https://fastapi.tiangolo.com)

Good luck! 💪
