# 🚀 Railway Deployment Guide

**Deploy Fish Disease Detection API to Railway in 5 minutes**

---

## 📋 Prerequisites

1. ✅ Git repo with all project files (you have this)
2. ✅ Railway account (free tier available)
3. ✅ GitHub account (to connect to Railway)
4. ✅ Model file `inceptionv3_fish_final.h5` committed to repo

---

## ⚠️ IMPORTANT: Model File

**The model file is LARGE (~136 MB).** Railway has file size limits.

### Option A: Include model in repo (simple)
```bash
# Ensure model is in project root
ls -lh inceptionv3_fish_final.h5
# Should show ~136 MB

# Commit to git
git add inceptionv3_fish_final.h5
git commit -m "Add ML model"
git push
```

### Option B: Download on deploy (recommended for large files)
If model is > 250 MB or Railway fails, add this to your build:

Create `build.sh`:
```bash
#!/bin/bash
# This runs during Railway deployment
echo "Model already included or will be downloaded"
```

---

## 🎯 Step 1: Prepare GitHub Repository

1. Ensure all files are committed:
```bash
git status
# Should show: "working tree clean"
```

2. Required files in repo:
```
.
├── main.py                          ✅
├── requirements.txt                 ✅ (updated to TF 2.16.2)
├── runtime.txt                      ✅ (Python 3.9)
├── Procfile                         ✅
├── .env.example                     ✅
├── inceptionv3_fish_final.h5        ✅ (model file)
├── static/
│   ├── index.html
│   ├── script.js
│   └── style.css
└── README.md
```

3. Push to GitHub:
```bash
git push origin main
```

---

## 🔧 Step 2: Create Railway Project

1. Go to **railway.app**
2. Sign in with GitHub
3. Click **"Create New Project"**
4. Select **"Deploy from GitHub repo"**
5. Choose your Fish Disease API repo
6. Click **"Deploy"**

Railway will:
- ✅ Install Python 3.9
- ✅ Install dependencies (requirements.txt)
- ✅ Start the server (Procfile)
- ✅ Assign a public URL

---

## 🌍 Step 3: Configure Environment Variables

In Railway dashboard:

1. Click your project → **"Settings"**
2. Go to **"Variables"**
3. Add these variables:

| Variable | Value | Required |
|----------|-------|----------|
| `PORT` | `8000` | ✅ |
| `HOST` | `0.0.0.0` | ✅ |
| `MODEL_PATH` | `./inceptionv3_fish_final.h5` | ✅ |
| `TF_CPP_MIN_LOG_LEVEL` | `2` | (optional) |

4. Click **"Save"**

Railway will automatically redeploy with new variables.

---

## ✅ Step 4: Verify Deployment

Once deployment finishes (green checkmark), Railway gives you a public URL:

Example: `https://fish-disease-api-xyz.railway.app`

### Test endpoints:

```bash
# Health check
curl https://fish-disease-api-xyz.railway.app/health

# Classes
curl https://fish-disease-api-xyz.railway.app/classes

# API docs (open in browser)
https://fish-disease-api-xyz.railway.app/docs
```

All should respond! ✅

---

## 📱 Step 5: Update Flutter App

Update your Flutter `ApiConfig`:

```dart
class ApiConfig {
  // Production URL (Railway)
  static const String productionUrl = 'https://fish-disease-api-xyz.railway.app';
  
  // Local development URL
  static const String localNetworkUrl = 'http://192.168.5.150:8000';
  
  // Use production URL
  static String getBaseUrl() => productionUrl; // or localNetworkUrl for dev
}
```

Then update your predict call:
```dart
final url = Uri.parse('${ApiConfig.getBaseUrl()}/predict');
```

---

## 🧪 Step 6: Test on Production

1. Update Flutter app with Railway URL
2. Hot reload
3. Upload a fish image
4. Should work! 🚀

---

## 📊 Monitoring & Logs

### View logs in Railway:

1. Go to project dashboard
2. Click **"Logs"** tab
3. See real-time server logs

Example logs:
```
INFO:     Started server process [1234]
INFO:     Application startup complete.
INFO:     192.168.x.x - "GET /health HTTP/1.1" 200
INFO:     192.168.x.x - "POST /predict HTTP/1.1" 200
```

### Check memory usage:
```
Railway Dashboard → Metrics tab → Memory/CPU
```

---

## ⚙️ Advanced: Custom Domain

If you want a custom domain (optional):

1. Railway dashboard → **"Settings"** → **"Domains"**
2. Add custom domain (e.g., `api.mysite.com`)
3. Configure DNS records
4. Railway handles HTTPS automatically

---

## 🆘 Troubleshooting

### Problem: Build fails - "Module not found"
**Solution**: Ensure `requirements.txt` has all dependencies:
```bash
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Update requirements"
git push
```

### Problem: Deployment hangs on "Installing dependencies"
**Solution**: TensorFlow takes time. Be patient (can take 10+ minutes).

### Problem: 503 - Model not loaded
**Solution**: 
- Check MODEL_PATH env var is set correctly
- Ensure model file is in repo and committed
- Check logs for errors

### Problem: CORS errors from Flutter
**Solution**: Already enabled in `main.py`:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ← Allows all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Problem: Large file upload fails
**Solution**: Railroad has file size limits. Check:
- Max request size (usually 100 MB)
- If exceeding, reduce image size in Flutter before upload

---

## 💰 Cost

Railway pricing (as of April 2026):

- **Free tier**: $5/month free credit
- **Pay as you go**: ~$0.50/GB RAM/month
- **Our API**: Uses ~400-600 MB RAM
- **Cost**: Free or $2-3/month

Very affordable! ✅

---

## 🔄 Deploying Updates

After making changes:

```bash
# Make changes locally
# Test locally: python3 main.py

# Commit
git add .
git commit -m "Your changes"

# Push to GitHub
git push origin main

# Railway automatically redeploys within 1-2 minutes
# Check dashboard for progress
```

---

## 📝 Complete Checklist

- ✅ All files in GitHub repo
- ✅ Model file committed (or download script added)
- ✅ requirements.txt has TensorFlow 2.16.2
- ✅ runtime.txt specifies Python 3.9
- ✅ Procfile configured
- ✅ Environment variables set in Railway
- ✅ Endpoints tested and responding
- ✅ Flutter app updated with Railway URL
- ✅ Image upload works end-to-end

---

## 🎉 You're Live!

Your API is now deployed and accessible worldwide at:

```
https://your-railway-url.railway.app
```

**Share this URL with anyone who wants to use your API!** 🌍

---

## 📞 Support

- Railway docs: railway.app/docs
- GitHub issues: Your repo issues
- API errors: Check `/docs` endpoint

---

**Status**: ✅ Ready to Deploy  
**Date**: April 16, 2026

Happy deploying! 🚀
