# 🚀 Deployment Guide

Panduan deploy Humane AI Content Repurposer Optimizer ke berbagai platform.

## 📦 Persiapan

Pastikan semua file berikut ada:
- `app.py` (aplikasi utama)
- `requirements.txt` (dependencies)
- `README.md` (dokumentasi)
- `.streamlit/config.toml` (konfigurasi)

## 🌐 Deploy ke Streamlit Cloud (Recommended)

### Langkah-langkah:

1. **Push ke GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit - Humane AI Content Repurposer"
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Deploy di Streamlit Cloud:**
   - Kunjungi: https://share.streamlit.io/
   - Login dengan GitHub
   - Klik "New app"
   - Pilih repository Anda
   - Main file: `app.py`
   - Klik "Deploy"

3. **Custom Domain (Optional):**
   - Beli domain (Namecheap, GoDaddy, dll)
   - Setup CNAME di Streamlit Cloud settings
   - Point domain ke Streamlit app

**Advantages:**
- ✅ Gratis untuk public apps
- ✅ Auto-scaling
- ✅ SSL certificate included
- ✅ Easy updates via GitHub push

## 🐳 Deploy dengan Docker

### Dockerfile:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Build & Run:

```bash
# Build image
docker build -t humane-ai-repurposer .

# Run container
docker run -p 8501:8501 humane-ai-repurposer

# Access at: http://localhost:8501
```

### Deploy ke Docker Hub:

```bash
docker tag humane-ai-repurposer yourusername/humane-ai-repurposer:latest
docker push yourusername/humane-ai-repurposer:latest
```

## ☁️ Deploy ke Cloud Platforms

### 1. **Heroku**

```bash
# Install Heroku CLI
heroku login
heroku create your-app-name

# Create Procfile
echo "web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0" > Procfile

# Deploy
git push heroku main
```

### 2. **Railway.app**

1. Connect GitHub repo
2. Auto-detects Python app
3. Configure: `streamlit run app.py`
4. Deploy automatically

### 3. **Render.com**

1. Create new Web Service
2. Connect GitHub repo
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`

### 4. **Google Cloud Run**

```bash
# Build with Cloud Build
gcloud builds submit --tag gcr.io/PROJECT_ID/humane-ai-repurposer

# Deploy
gcloud run deploy humane-ai-repurposer \
  --image gcr.io/PROJECT_ID/humane-ai-repurposer \
  --platform managed \
  --region asia-southeast2 \
  --allow-unauthenticated
```

### 5. **AWS EC2**

```bash
# SSH ke EC2 instance
ssh -i your-key.pem ubuntu@your-ec2-ip

# Install dependencies
sudo apt update
sudo apt install python3-pip
pip3 install -r requirements.txt

# Run dengan nohup
nohup streamlit run app.py --server.port=8501 &

# Setup Nginx reverse proxy (optional)
sudo apt install nginx
# Configure /etc/nginx/sites-available/default
```

## 🔐 Environment Variables (untuk Production)

Jika extend dengan API keys di future:

```bash
# .env file
HUGGINGFACE_API_KEY=your_key_here
OPENAI_API_KEY=your_key_here
PENNYLANE_API_KEY=your_key_here
```

Load di app.py:
```python
import os
from dotenv import load_dotenv

load_dotenv()

HF_API_KEY = os.getenv('HUGGINGFACE_API_KEY')
```

## 📊 Monitoring & Analytics

### Streamlit Cloud:
- Built-in analytics di dashboard
- Usage metrics
- Error logs

### Custom Analytics:
```python
# Add to app.py
import mixpanel
mp = mixpanel.Mixpanel('YOUR_TOKEN')

# Track events
mp.track('content_processed', {
    'platform': platform,
    'ethics_level': ethics_level,
    'fair_score': fair_score
})
```

## 💰 Monetization Setup

### Stripe Integration (untuk SaaS):

```python
import stripe
stripe.api_key = 'your_stripe_key'

# Create checkout session
session = stripe.checkout.Session.create(
    payment_method_types=['card'],
    line_items=[{
        'price': 'price_xxxxx',  # Stripe price ID
        'quantity': 1,
    }],
    mode='subscription',
    success_url='https://your-app.com/success',
    cancel_url='https://your-app.com/cancel',
)
```

### Pricing Tiers (Contoh):
- **Free:** 5 repurpose/month
- **Pro ($29/mo):** 100 repurpose/month + advanced analytics
- **Agency ($99/mo):** Unlimited + team collaboration
- **Enterprise ($299/mo):** Custom AI models + white label

## 🔧 Maintenance

### Update App:
```bash
git pull origin main
# Streamlit Cloud auto-deploys on push
```

### Backup Data:
```bash
# Backup user data (jika ada database)
pg_dump your_database > backup.sql

# Backup file uploads
tar -czf uploads_backup.tar.gz /path/to/uploads
```

### Monitor Performance:
- Use Streamlit built-in profiler
- Monitor memory usage
- Set up error alerts (Sentry, Rollbar)

## 📞 Support & Scaling

**Untuk scale ke $20k MRR:**
1. Implement user authentication (Auth0, Firebase)
2. Add payment processing (Stripe, Paddle)
3. Setup database (PostgreSQL, MongoDB)
4. Add team collaboration features
5. Implement API endpoints (FastAPI)
6. Add usage tracking & limits
7. Setup customer support (Intercom, Zendesk)
8. Marketing automation (HubSpot, Mailchimp)

---

**Contact:** aryhharyanto@proton.me  
**Project:** Humane AI Content Repurposer Optimizer
