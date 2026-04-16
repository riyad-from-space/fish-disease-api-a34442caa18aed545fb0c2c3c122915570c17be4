# Fish Disease Detection API - Quick Start Guide

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- pip
- Virtual environment support

### Installation & Setup

```bash
# 1. Navigate to project directory
cd /Users/riyadafromspace/Downloads/fish-disease-api-a34442caa18aed545fb0c2c3c122915570c17be4

# 2. Create virtual environment (if not already created)
python3 -m venv venv

# 3. Activate virtual environment
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt
```

### Running the Server

```bash
# Start the API server
uvicorn main:app --host 127.0.0.1 --port 8000

# For auto-reload during development
uvicorn main:app --host 127.0.0.1 --port 8000 --reload

# For production (all interfaces)
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Accessing the Application

- **Web UI**: http://localhost:8000
- **API Docs (Swagger)**: http://localhost:8000/docs
- **API Docs (ReDoc)**: http://localhost:8000/redoc

---

## 📚 API Reference

### 1. Health Check
Check if the API is running and model is loaded.

```bash
curl http://localhost:8000/health
```

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "num_classes": 7
}
```

### 2. Get Disease Classes
Retrieve all available disease classifications.

```bash
curl http://localhost:8000/classes
```

**Response:**
```json
{
  "classes": [
    "Bacterial Red disease",
    "Bacterial diseases - Aeromoniasis",
    "Bacterial gill disease",
    "Fungal diseases Saprolegniasis",
    "Healthy Fish",
    "Parasitic diseases",
    "Viral diseases White tail disease"
  ],
  "num_classes": 7
}
```

### 3. Predict Fish Disease
Upload an image for disease prediction.

```bash
curl -X POST \
  -F "file=@fish_image.png" \
  http://localhost:8000/predict
```

**Response:**
```json
{
  "success": true,
  "predicted_class": "Healthy Fish",
  "confidence": 0.92,
  "confidence_percentage": "92.00%",
  "all_predictions": [
    {
      "class": "Healthy Fish",
      "confidence": 0.92
    },
    ...
  ],
  "image_size": [224, 224],
  "is_fish": true,
  "is_uncertain": false,
  "message": "The fish appears to be healthy!..."
}
```

---

## 🎯 Usage Examples

### Python
```python
import requests

# Send image to API
with open('fish_image.png', 'rb') as f:
    files = {'file': f}
    response = requests.post('http://localhost:8000/predict', files=files)
    result = response.json()
    print(f"Diagnosis: {result['predicted_class']}")
    print(f"Confidence: {result['confidence_percentage']}")
```

### JavaScript/Frontend
```javascript
const formData = new FormData();
formData.append('file', imageFile);

const response = await fetch('/predict', {
  method: 'POST',
  body: formData
});

const result = await response.json();
console.log(`Diagnosis: ${result.predicted_class}`);
console.log(`Confidence: ${result.confidence_percentage}`);
```

### cURL
```bash
# Upload image
curl -X POST \
  -F "file=@fish_image.png" \
  http://localhost:8000/predict | jq .

# Pretty print with jq
curl -s http://localhost:8000/predict -F "file=@fish_image.png" | python3 -m json.tool
```

---

## 🧪 Running Tests

```bash
# Run comprehensive test suite
python3 test_api.py

# Test specific endpoints
curl -s http://localhost:8000/health | python3 -m json.tool
curl -s http://localhost:8000/classes | python3 -m json.tool
```

---

## 📁 Project Structure

```
fish-disease-api/
├── main.py                      # FastAPI application
├── inceptionv3_fish_final.h5   # Trained model
├── requirements.txt             # Python dependencies
├── test_api.py                  # Test suite
├── TEST_REPORT.md              # Testing report
├── README.md                    # Project documentation
├── setup.sh                     # Setup script
├── run.sh                       # Run script
├── Procfile                     # Heroku deployment
├── static/
│   ├── index.html              # Web UI
│   ├── script.js               # Frontend logic
│   └── style.css               # Styling
└── venv/                        # Python virtual environment
```

---

## ⚙️ Configuration

### Environment Variables

```bash
# Model path (optional, default: ./inceptionv3_fish_final.h5)
export MODEL_PATH="./inceptionv3_fish_final.h5"

# Server port (optional, default: 8000)
export PORT=8000
```

### Model Details

- **Architecture**: InceptionV3
- **Input Size**: 224×224 pixels (RGB)
- **Classes**: 7 disease types
- **Output**: Confidence scores for each class

### Image Requirements

- **Format**: JPEG, PNG, or JPEG
- **Size**: Any (resized to 224×224 internally)
- **Quality**: Clear, well-lit images work best
- **Max File Size**: 10 MB

---

## 🔍 Troubleshooting

### Server won't start
```bash
# Check if port 8000 is in use
lsof -i :8000

# Use a different port
uvicorn main:app --port 8001
```

### Model file not found
```bash
# Ensure model file exists
ls -lh inceptionv3_fish_final.h5

# Or specify custom path
export MODEL_PATH="/path/to/model.h5"
```

### SSL/OpenSSL warnings
These are non-critical warnings. To fix:
```bash
# Update urllib3
pip install --upgrade urllib3
```

### Import errors
```bash
# Reinstall dependencies
pip install -r requirements.txt

# Or upgrade packages
pip install --upgrade -r requirements.txt
```

---

## 📊 Response Status Codes

| Code | Meaning | Example |
|------|---------|---------|
| 200 | Success | Prediction completed |
| 400 | Bad Request | Invalid file type |
| 422 | Unprocessable Entity | Missing required field |
| 500 | Server Error | Model processing error |
| 503 | Service Unavailable | Model not loaded |

---

## 🚀 Deployment

### Local Testing
```bash
uvicorn main:app --host 127.0.0.1 --port 8000
```

### Production Deployment
```bash
# Using Gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app

# Using Docker
docker build -t fish-disease-api .
docker run -p 8000:8000 fish-disease-api

# Using Heroku
git push heroku main
```

---

## 📞 Support

For issues or questions:
1. Check the TEST_REPORT.md for detailed information
2. Review server logs for error messages
3. Verify model file exists and is valid
4. Check Python and package versions match requirements

---

## ✅ Verification Checklist

Before deployment, verify:
- [ ] Virtual environment activated
- [ ] All dependencies installed (`pip freeze`)
- [ ] Model file present and valid (136+ MB)
- [ ] Server starts without errors
- [ ] Health endpoint responds (GET /health)
- [ ] Web UI loads (GET /)
- [ ] Image upload works (POST /predict)
- [ ] API documentation available (GET /docs)
- [ ] Test suite passes (`python3 test_api.py`)

---

**Status**: ✅ Ready for Production

Last Updated: April 16, 2026
