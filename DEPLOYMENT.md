# 🚀 Deployment Guide - Unified Payer Assist Solution

## ⚠️ Important Note About Vercel

**Vercel does not natively support Streamlit applications.** Vercel is optimized for:
- Next.js applications
- Static websites
- Serverless functions

For Streamlit apps, use one of these **recommended alternatives**:

---

## ✅ Option 1: Streamlit Community Cloud (RECOMMENDED)

**Best for:** Quick deployment, free hosting, purpose-built for Streamlit

### Prerequisites
- GitHub account
- Git installed locally

### Step 1: Initialize Git Repository

```bash
cd /Users/harishankarnagarajan/Documents/priorauth

# Initialize git
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Unified Payer Assist Solution"
```

### Step 2: Create GitHub Repository

1. Go to [https://github.com/new](https://github.com/new)
2. Create a new repository named `payer-assist-solution`
3. **Do NOT initialize with README** (we already have files)
4. Click "Create repository"

### Step 3: Push to GitHub

```bash
# Add GitHub remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/payer-assist-solution.git

# Push code
git branch -M main
git push -u origin main
```

### Step 4: Deploy to Streamlit Community Cloud

1. Go to [https://share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click **"New app"**
4. Select:
   - **Repository:** `YOUR_USERNAME/payer-assist-solution`
   - **Branch:** `main`
   - **Main file path:** `app.py`
5. Click **"Deploy!"**

### Step 5: Access Your App

Your app will be available at:
```
https://YOUR_USERNAME-payer-assist-solution-app-xxxxx.streamlit.app
```

**Deployment time:** ~2-3 minutes

### Features
✅ **Free hosting**
✅ **Automatic updates** when you push to GitHub
✅ **Custom domain** support
✅ **HTTPS** included
✅ **Built for Streamlit**

---

## ✅ Option 2: Render

**Best for:** More control, persistent storage options

### Prerequisites
- GitHub account (or GitLab/Bitbucket)
- Render account ([https://render.com](https://render.com))

### Step 1: Prepare Repository

Follow Steps 1-3 from Option 1 (Initialize Git and push to GitHub)

### Step 2: Create Web Service on Render

1. Go to [https://render.com](https://render.com)
2. Sign up/Sign in
3. Click **"New +"** → **"Web Service"**
4. Connect your GitHub repository
5. Select `payer-assist-solution` repository

### Step 3: Configure Service

**Settings:**
- **Name:** `payer-assist-solution`
- **Environment:** `Python 3`
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`
- **Instance Type:** `Free`

### Step 4: Deploy

1. Click **"Create Web Service"**
2. Wait for deployment (3-5 minutes)

### Step 5: Access Your App

Your app will be available at:
```
https://payer-assist-solution.onrender.com
```

### Features
✅ **Free tier** available
✅ **Automatic deploys** from GitHub
✅ **Custom domains**
✅ **Environment variables**
⚠️ Free tier may sleep after inactivity (cold starts)

---

## ✅ Option 3: Heroku

**Best for:** Enterprise deployments, scalability

### Prerequisites
- Heroku account
- Heroku CLI installed

### Step 1: Install Heroku CLI

**macOS:**
```bash
brew tap heroku/brew && brew install heroku
```

**Windows:**
Download from [https://devcenter.heroku.com/articles/heroku-cli](https://devcenter.heroku.com/articles/heroku-cli)

### Step 2: Create Required Files

Create `Procfile`:
```bash
echo "web: streamlit run app.py --server.port=\$PORT --server.address=0.0.0.0" > Procfile
```

Create `setup.sh`:
```bash
cat > setup.sh << 'EOF'
mkdir -p ~/.streamlit/

echo "\
[general]\n\
email = \"your-email@domain.com\"\n\
" > ~/.streamlit/credentials.toml

echo "\
[server]\n\
headless = true\n\
enableCORS=false\n\
port = \$PORT\n\
" > ~/.streamlit/config.toml
EOF
```

Make executable:
```bash
chmod +x setup.sh
```

### Step 3: Deploy to Heroku

```bash
# Login to Heroku
heroku login

# Create Heroku app
heroku create payer-assist-solution

# Push to Heroku
git push heroku main

# Open app
heroku open
```

### Features
✅ **Scalable**
✅ **Add-ons** available
✅ **Custom domains**
⚠️ **Not free** (starting at $7/month after free trial)

---

## ✅ Option 4: Docker + Any Cloud Provider

**Best for:** Maximum control, any cloud provider

### Step 1: Create Dockerfile

Already created! See below.

### Step 2: Build Image

```bash
docker build -t payer-assist-solution .
```

### Step 3: Run Locally

```bash
docker run -p 8501:8501 payer-assist-solution
```

### Step 4: Deploy to Cloud

**Deploy to:**
- **AWS ECS**
- **Google Cloud Run**
- **Azure Container Instances**
- **DigitalOcean App Platform**

See provider-specific documentation for container deployment.

---

## 🐳 Dockerfile

Create `Dockerfile` in project root:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose Streamlit port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Run application
ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

---

## 📊 Deployment Comparison

| Platform | Cost | Ease | Speed | Best For |
|----------|------|------|-------|----------|
| **Streamlit Cloud** | Free | ⭐⭐⭐⭐⭐ | Fast | Demos, POCs |
| **Render** | Free/Paid | ⭐⭐⭐⭐ | Medium | Production |
| **Heroku** | Paid | ⭐⭐⭐⭐ | Fast | Enterprise |
| **Docker** | Varies | ⭐⭐⭐ | Varies | Custom needs |

---

## 🔧 Environment Configuration

### Secrets Management

For production, you may want to add secrets:

**Streamlit Cloud:**
1. Go to app settings
2. Click "Secrets"
3. Add secrets in TOML format

**Example `.streamlit/secrets.toml`:**
```toml
[database]
host = "your-db-host"
port = 5432
username = "your-username"
password = "your-password"

[api]
payer_api_key = "your-api-key"
```

---

## 🚀 Quick Deploy Script

**For Streamlit Community Cloud:**

```bash
#!/bin/bash

# Quick deploy to Streamlit Cloud
echo "🚀 Deploying to Streamlit Community Cloud..."

# Initialize git if not already
if [ ! -d .git ]; then
    git init
    git add .
    git commit -m "Initial commit"
fi

# Prompt for GitHub username
read -p "Enter your GitHub username: " username

# Create GitHub repo (requires GitHub CLI)
gh repo create payer-assist-solution --public --source=. --remote=origin --push

echo "✅ Code pushed to GitHub!"
echo "📝 Next steps:"
echo "1. Go to https://share.streamlit.io"
echo "2. Sign in with GitHub"
echo "3. Click 'New app'"
echo "4. Select: $username/payer-assist-solution"
echo "5. Main file: app.py"
echo "6. Click Deploy!"
```

Save as `deploy.sh` and run:
```bash
chmod +x deploy.sh
./deploy.sh
```

---

## ✅ Post-Deployment Checklist

After deploying, verify:

- [ ] App loads successfully
- [ ] All three modules are accessible
- [ ] Test data works (eligibility, PA, claims)
- [ ] Documents can be downloaded
- [ ] Navigation between modules works
- [ ] No console errors
- [ ] Mobile responsive (test on phone)

---

## 🔍 Troubleshooting

### Issue: App won't start

**Check:**
- `requirements.txt` is present
- All dependencies are listed
- Python version matches runtime.txt

### Issue: Module import errors

**Fix:**
- Ensure all `__init__.py` files exist
- Check file paths are relative
- Verify folder structure is correct

### Issue: Data not loading

**Fix:**
- Verify `data/` folder is committed to git
- Check JSON files are valid
- Ensure data_loader.py uses relative paths

### Issue: Slow cold starts (Render free tier)

**Solution:**
- Upgrade to paid tier
- Use Streamlit Community Cloud instead
- Keep app "warm" with uptime monitoring

---

## 📱 Custom Domain Setup

### Streamlit Community Cloud

1. Go to app settings
2. Click "Custom domain"
3. Add your domain (e.g., `demo.yourcompany.com`)
4. Add CNAME record in DNS:
   ```
   CNAME: demo → your-app.streamlit.app
   ```

### Render

1. Go to service settings
2. Click "Custom domain"
3. Add domain and follow DNS instructions

---

## 🎯 Recommended Approach

**For Your Demo:**

**Best Choice: Streamlit Community Cloud**

**Why?**
✅ Free
✅ Fastest deployment (< 5 minutes)
✅ Built specifically for Streamlit
✅ Auto-deploys on git push
✅ No configuration needed
✅ HTTPS included

**Steps:**
1. Push code to GitHub (2 minutes)
2. Connect to Streamlit Cloud (1 minute)
3. Deploy (2 minutes)
4. **Done!** Share your URL

---

## 🔗 Useful Links

- **Streamlit Docs:** [https://docs.streamlit.io/streamlit-community-cloud](https://docs.streamlit.io/streamlit-community-cloud)
- **Render Docs:** [https://render.com/docs/deploy-streamlit](https://render.com/docs/deploy-streamlit)
- **Heroku Docs:** [https://devcenter.heroku.com/articles/getting-started-with-python](https://devcenter.heroku.com/articles/getting-started-with-python)

---

## 📞 Need Help?

If deployment fails:
1. Check application logs
2. Verify all files are committed
3. Test locally first (`streamlit run app.py`)
4. Check requirements.txt has all dependencies

---

**Ready to deploy? Start with Streamlit Community Cloud! 🚀**
