# 🚀 Deploy Your App - Simple Steps

## ⚠️ Important: Vercel Won't Work

**Vercel does not support Streamlit apps.** Use **Streamlit Community Cloud** instead (it's free and easier!).

---

## ✅ Easiest Way: Streamlit Community Cloud (FREE)

### Step 1: Push to GitHub (5 minutes)

**Option A: Use the automated script**
```bash
cd /Users/harishankarnagarajan/Documents/priorauth
./deploy_streamlit_cloud.sh
```

**Option B: Manual steps**
```bash
# Navigate to project
cd /Users/harishankarnagarajan/Documents/priorauth

# Initialize git (if not already)
git init
git add .
git commit -m "Initial commit: Unified Payer Assist Solution"

# Create GitHub repo at: https://github.com/new
# Name it: payer-assist-solution
# Make it: Public
# DO NOT check "Add README"

# Push to GitHub (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/payer-assist-solution.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy to Streamlit Cloud (2 minutes)

1. Go to: **https://share.streamlit.io**
2. Click **"Sign in with GitHub"**
3. Click **"New app"**
4. Fill in:
   - **Repository:** Select `YOUR_USERNAME/payer-assist-solution`
   - **Branch:** `main`
   - **Main file path:** `app.py`
5. Click **"Deploy!"**

### Step 3: Done! 🎉

Your app will be live at:
```
https://YOUR_USERNAME-payer-assist-solution-app-xxxxx.streamlit.app
```

⏱️ **Total time:** ~7 minutes
💰 **Cost:** FREE
🔄 **Auto-updates:** YES (every time you push to GitHub)

---

## 📝 Quick Checklist

Before deploying:
- [ ] All files are saved
- [ ] App runs locally (`streamlit run app.py`)
- [ ] You have a GitHub account
- [ ] Git is installed on your computer

After deploying:
- [ ] App loads without errors
- [ ] Test all three modules
- [ ] Try downloading documents
- [ ] Share the URL!

---

## 🔧 If Something Goes Wrong

### "Git not found"
```bash
# macOS
brew install git

# Check installation
git --version
```

### "Push rejected"
```bash
# Make sure you created the GitHub repo first
# Make sure repo name matches exactly
# Try removing and re-adding remote:
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/payer-assist-solution.git
git push -u origin main
```

### "App won't deploy"
1. Check deployment logs in Streamlit Cloud
2. Verify `requirements.txt` exists
3. Make sure all files are pushed to GitHub
4. Try redeploying from Streamlit Cloud dashboard

---

## 🎯 Next Steps After Deployment

1. **Share your URL** with stakeholders
2. **Add a custom domain** (optional, in Streamlit Cloud settings)
3. **Monitor usage** in Streamlit Cloud analytics
4. **Update code** by simply pushing to GitHub (auto-deploys!)

---

## 💡 Pro Tips

✅ **Free custom domain:** You can use a subdomain like `demo.yourcompany.com`
✅ **Password protect:** Available in Streamlit Cloud settings
✅ **Analytics:** Built-in usage tracking
✅ **Easy updates:** Just `git push` to update the live app!

---

## 📞 Still Need Help?

1. Read the full guide: [DEPLOYMENT.md](DEPLOYMENT.md)
2. Check Streamlit docs: https://docs.streamlit.io/streamlit-community-cloud
3. Watch video tutorial: https://youtu.be/HKoOBiAaHGg

---

**Ready? Run this command to start:**

```bash
./deploy_streamlit_cloud.sh
```

🎉 **You'll have a live demo in ~7 minutes!**
