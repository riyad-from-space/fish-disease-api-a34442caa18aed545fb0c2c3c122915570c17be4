# ✅ Railway Deployment Checklist

**Quick reference before deploying to Railway**

---

## 🔍 Pre-Deployment Checklist

- [ ] All files committed to GitHub
  ```bash
  git status  # Should show "working tree clean"
  ```

- [ ] Model file present (136 MB)
  ```bash
  ls -lh inceptionv3_fish_final.h5  # Should show ~136 MB
  ```

- [ ] requirements.txt has TensorFlow 2.16.2
  ```bash
  grep "tensorflow==" requirements.txt  # Should show 2.16.2
  ```

- [ ] runtime.txt exists with Python 3.9
  ```bash
  cat runtime.txt  # Should show python-3.9.19
  ```

- [ ] Procfile configured correctly
  ```bash
  cat Procfile  # Should show: web: python main.py
  ```

- [ ] main.py uses PORT env variable
  ```bash
  grep "port = int(os.getenv" main.py
  ```

- [ ] Static files mounted (for web UI)
  ```bash
  grep "mount.*static" main.py  # Should exist
  ```

---

## 🚀 Deployment Steps

1. **Push to GitHub**
   ```bash
   git push origin main
   ```

2. **Go to Railway.app**
   - Sign in with GitHub
   - Create new project
   - Connect to your repo

3. **Set Environment Variables**
   - PORT: `8000`
   - HOST: `0.0.0.0`
   - MODEL_PATH: `./inceptionv3_fish_final.h5`
   - TF_CPP_MIN_LOG_LEVEL: `2` (optional)

4. **Deploy**
   - Railway auto-deploys on push
   - Wait for green checkmark
   - Get public URL

5. **Test**
   ```bash
   curl https://your-url.railway.app/health
   ```

---

## 🧪 Testing After Deploy

```bash
# Replace with your Railway URL
RAILWAY_URL="https://your-railway-url.railway.app"

# Test 1: Health
curl $RAILWAY_URL/health

# Test 2: Classes
curl $RAILWAY_URL/classes

# Test 3: API docs (open in browser)
# $RAILWAY_URL/docs

# Test 4: Predict (with a test image)
curl -X POST "$RAILWAY_URL/predict" \
  -F "file=@test_fish.jpg"
```

---

## 📱 Update Flutter

```dart
// In your Flutter app ApiConfig
static const String railwayUrl = 'https://your-railway-url.railway.app';
static const String localUrl = 'http://192.168.5.150:8000';

// Use Railway for production
static String getUrl() => railwayUrl;
```

---

## 🆘 Quick Troubleshooting

| Issue | Fix |
|-------|-----|
| Build fails | Check requirements.txt format |
| Slow deployment | TensorFlow install takes 10+ min |
| Model not found | Ensure model file in repo |
| CORS errors | Already enabled in main.py |
| 503 error | Check logs, model loading |

---

## 📊 Monitor Deployment

In Railway dashboard:
- **Deployments tab**: See history
- **Logs tab**: Real-time logs
- **Metrics tab**: CPU/Memory usage

---

## ✨ Done!

Your API is live and can be accessed from anywhere! 🌍

```
https://your-railway-url.railway.app
```

---

**Last Updated**: April 16, 2026
