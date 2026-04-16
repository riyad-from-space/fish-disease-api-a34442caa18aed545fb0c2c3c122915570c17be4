# 🔧 How the API is Generated from Model to Working API

**A Complete Step-by-Step Guide**

This document explains exactly how we took an AI model file and turned it into a working API that anyone can use.

---

## 📊 The Complete Journey

```
ML Model (inceptionv3_fish_final.h5)
    ↓
Load Model into Python
    ↓
Create API Framework (FastAPI)
    ↓
Define Endpoints (URL paths)
    ↓
Add Image Processing
    ↓
Add Prediction Logic
    ↓
Add Web Interface
    ↓
Start Server
    ↓
Working API! ✅
```

Let's go through each step in detail.

---

## 🎯 STEP 1: The Machine Learning Model File

**What is it?**

The file: `inceptionv3_fish_final.h5`
- Size: 136+ MB
- Type: HDF5 format (Hierarchical Data Format)
- Contains: Pre-trained InceptionV3 neural network
- Trained on: Thousands of fish disease images

**What's inside the model?**

```
inceptionv3_fish_final.h5
├─ Weights (numbers that learned from data)
├─ Architecture (how layers are connected)
├─ Layer definitions (224×224 input → 7 outputs)
└─ Preprocessing information
```

**What can it do?**

Input: Fish image (224×224 pixels)
Output: 7 disease probabilities (one for each disease)

Example output:
```
Healthy Fish: 0.05
Red disease: 0.92 ← Highest = prediction
Aeromoniasis: 0.02
Gill disease: 0.01
Saprolegniasis: 0.00
Parasitic: 0.00
Viral: 0.00
```

---

## 🐍 STEP 2: Load Model into Python

**The Code:**

```python
import tensorflow as tf
from tensorflow import keras

# Load the model
model = keras.models.load_model("./inceptionv3_fish_final.h5")
```

**What happens:**

1. Python reads the .h5 file
2. TensorFlow reconstructs the neural network
3. Loads all the learned weights
4. Model is ready to use in memory

**Result:**
- ✅ Model loaded
- ✅ Ready to make predictions
- ✅ Takes ~5 seconds to load

---

## 🌐 STEP 3: Create API Framework (FastAPI)

**The Code:**

```python
from fastapi import FastAPI

app = FastAPI(
    title="Fish Disease Detection API",
    description="AI-powered fish disease detection using InceptionV3",
    version="1.0.0"
)
```

**What is FastAPI?**

- Modern Python web framework
- Takes Python functions and turns them into API endpoints
- Automatically generates documentation
- Built-in error handling
- Very fast (hence the name!)

**What does it do?**

It listens for requests from users:
- User visits website
- User sends image
- FastAPI receives it
- Passes to our code
- Returns results

---

## 🛣️ STEP 4: Define Endpoints (URL Paths)

**What are endpoints?**

URLs that do something specific:

| URL | What it does |
|-----|-------------|
| `http://localhost:8000/` | Serves web page |
| `http://localhost:8000/health` | Checks if system works |
| `http://localhost:8000/predict` | Analyzes fish image |
| `http://localhost:8000/classes` | Lists diseases |
| `http://localhost:8000/docs` | API documentation |

**The Code for Each:**

### Endpoint 1: Root (`/`)

```python
@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve the main HTML page"""
    with open("static/index.html", "r") as f:
        return f.read()
```

**What it does:**
- User visits: `http://localhost:8000/`
- System returns: HTML web page
- User sees: Upload form

**Flow:**
```
User types URL
     ↓
FastAPI gets request
     ↓
Reads index.html file
     ↓
Sends to browser
     ↓
Browser displays webpage
```

---

### Endpoint 2: Health Check (`/health`)

```python
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "num_classes": len(class_names)
    }
```

**What it does:**
- Checks if system is working
- Returns JSON response

**Example response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "num_classes": 7
}
```

**Used for:**
- Monitoring (is the system up?)
- Alerts (send notification if down)
- Health dashboards

---

### Endpoint 3: Get Classes (`/classes`)

```python
@app.get("/classes")
async def get_classes():
    """Get list of disease classes"""
    return {
        "classes": class_names,
        "num_classes": len(class_names)
    }
```

**What it does:**
- Returns list of all diseases

**Example response:**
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

**Used for:**
- Web UI (show disease list)
- Developers (know what to expect)
- Testing

---

### Endpoint 4: Predict (`/predict`) ⭐ MAIN ONE

```python
@app.post("/predict")
async def predict(file: UploadFile = File(...)) -> Dict:
    """
    Predict fish disease from uploaded image
    """
    # Code here (explained in next section)
```

**What it does:**
- Accepts image file from user
- Analyzes it
- Returns disease prediction
- This is the MAIN endpoint!

**Flow:**
```
User uploads image
     ↓
FastAPI receives file
     ↓
Passes to predict function
     ↓
Function processes image
     ↓
Function runs model
     ↓
Returns predictions
     ↓
User sees results
```

---

## 🖼️ STEP 5: Add Image Processing

**Why do we need this?**

The model was trained on specific image format:
- Size: 224×224 pixels
- Color: RGB
- Values: Between -1 and 1 (normalized)

Users upload:
- Any size (100×100, 1000×1000, etc.)
- Any format (JPG, PNG, etc.)
- Any value range (0-255)

**We need to convert!**

**The Code:**

```python
def preprocess_image(image: Image.Image) -> np.ndarray:
    """Preprocess image for model prediction"""
    
    # Step 1: Convert to RGB
    if image.mode != "RGB":
        image = image.convert("RGB")
    
    # Step 2: Resize to 224×224
    image = image.resize((224, 224))
    
    # Step 3: Convert to numbers (array)
    img_array = np.array(image)
    
    # Step 4: Normalize values
    img_array = tf.keras.applications.inception_v3.preprocess_input(img_array)
    
    # Step 5: Add batch dimension
    img_array = np.expand_dims(img_array, axis=0)
    
    return img_array
```

**Step-by-step visualization:**

```
User's Image (1920×1080, JPG)
    ↓
[STEP 1] Convert Format
    ↓ (Now RGB format)
    ↓
[STEP 2] Resize to 224×224
    ↓ (Now correct size)
    ↓
[STEP 3] Convert to Array
    ↓ (Now list of numbers)
    ↓
[STEP 4] Normalize (-1 to 1)
    ↓ (Now model-ready)
    ↓
[STEP 5] Add Batch Dimension
    ↓
Ready for Model! ✅
```

**Each step explained:**

| Step | Why | Example |
|------|-----|---------|
| Convert to RGB | Model expects RGB format | RGBA → RGB |
| Resize | Model input size is fixed | Any size → 224×224 |
| To Array | Model works with numbers | Image → [0,255] values |
| Normalize | Model trained this way | [0,255] → [-1,1] |
| Batch dimension | Model expects multiple images | (224,224,3) → (1,224,224,3) |

---

## 🧠 STEP 6: Add Prediction Logic

**The Code:**

```python
# Make prediction
predictions = model.predict(processed_image, verbose=0)

# Get the top prediction
predicted_class_idx = np.argmax(predictions[0])
confidence = float(predictions[0][predicted_class_idx])
```

**What happens:**

```
Processed Image (224×224)
     ↓
Model Analyzes
     ↓
Returns 7 probabilities
     [0.05, 0.92, 0.02, 0.01, 0.00, 0.00, 0.00]
     ↓
Find Highest = 0.92
     ↓
That's position 1 = "Red disease"
     ↓
Confidence = 92%
```

---

## 🔍 STEP 7: Add Quality Checks

**Why?**

Users might upload:
- Not a fish (rock, water, etc.)
- Blurry image
- Poor quality
- Irrelevant data

**We add checks:**

```python
# Check 1: Is confidence high enough?
if confidence < 0.40:
    return "Not a Fish"

# Check 2: Is prediction clear (not confused)?
if top_2_diff < 0.15:
    return "Uncertain"

# Check 3: Is image too uniform (like blank)?
if img_std < 15:
    return "Not a Fish"
```

**Quality metrics calculated:**

1. **Confidence**: 0-100% (higher = more sure)
2. **Entropy**: Measures uncertainty (lower = clearer decision)
3. **Top 2 Difference**: Gap between top 2 predictions
4. **Image Standard Deviation**: Variation in image (too low = blank)

---

## 💬 STEP 8: Generate Message

**The Code:**

```python
def get_disease_message(disease: str, confidence: float) -> str:
    """Generate informative message"""
    
    messages = {
        "Healthy Fish": "The fish appears to be healthy!",
        "Bacterial Red disease": "Bacterial Red disease detected. Immediate treatment needed.",
        "Fungal diseases Saprolegniasis": "Saprolegniasis detected. Apply antifungal treatment.",
        # ... more diseases
    }
    
    return messages.get(disease, "Consult a veterinarian")
```

**What it does:**

- Looks up disease in dictionary
- Returns helpful message
- Specific to each disease
- Includes action recommendations

**Example outputs:**

```
Disease: Healthy Fish
Message: "The fish appears to be healthy! Continue regular monitoring 
         and maintain good water quality."

Disease: Red disease
Message: "Bacterial Red disease detected. This serious infection causes 
         red sores. Immediate veterinary care and antibiotics needed. 
         Quarantine essential."
```

---

## 📤 STEP 9: Return Results

**The Code:**

```python
result = {
    "success": True,
    "predicted_class": "Red disease",
    "confidence": 0.92,
    "confidence_percentage": "92.00%",
    "all_predictions": [
        {"class": "Red disease", "confidence": 0.92},
        {"class": "Healthy", "confidence": 0.05},
        {"class": "Aeromoniasis", "confidence": 0.02},
        # ... rest of diseases
    ],
    "image_size": (400, 300),
    "is_fish": True,
    "message": "Bacterial Red disease detected. Immediate treatment needed."
}

return result
```

**JSON Format:**

```json
{
  "success": true,
  "predicted_class": "Bacterial Red disease",
  "confidence": 0.92,
  "confidence_percentage": "92.00%",
  "all_predictions": [
    {"class": "Bacterial Red disease", "confidence": 0.92},
    {"class": "Healthy Fish", "confidence": 0.05}
  ],
  "image_size": [400, 300],
  "is_fish": true,
  "message": "Bacterial Red disease detected..."
}
```

---

## 🎨 STEP 10: Create Web Interface

**The Code Files:**

### index.html (Structure)
```html
<div id="upload-area">
  <input type="file" id="image-input">
  <button id="predict-btn">Analyze</button>
</div>
<div id="results">
  <!-- Results appear here -->
</div>
```

### script.js (Logic)
```javascript
document.getElementById('predict-btn').addEventListener('click', async () => {
    const file = document.getElementById('image-input').files[0];
    
    // Create form with image
    const formData = new FormData();
    formData.append('file', file);
    
    // Send to API
    const response = await fetch('/predict', {
        method: 'POST',
        body: formData
    });
    
    // Get results
    const results = await response.json();
    
    // Display to user
    displayResults(results);
});
```

### style.css (Looks)
```css
#results {
    background: white;
    border: 2px solid green;
    padding: 20px;
    border-radius: 10px;
}
```

**Flow:**

```
User uploads image
     ↓ (HTML triggers)
     ↓
JavaScript catches event
     ↓
Creates form data
     ↓
Sends to /predict endpoint
     ↓
FastAPI processes
     ↓
Returns JSON
     ↓
JavaScript displays results
     ↓
User sees disease name & confidence
```

---

## 🚀 STEP 11: Start Server

**The Code:**

```python
if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        app,
        host="0.0.0.0",    # Listen on all addresses
        port=8000          # Port number
    )
```

**What happens when you run it:**

```bash
python3 main.py
```

**Output:**
```
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**What's running:**

```
Server Running on Port 8000
├─ Listening for requests
├─ Model loaded in memory
├─ Ready to receive images
├─ Processing predictions
└─ Returning results
```

---

## 🔄 Complete Request/Response Flow

**When user uploads image, what happens?**

```
┌─────────────────────────────────────────────────────────┐
│  USER SIDE (Browser)                                    │
│  ├─ User selects image                                  │
│  ├─ User clicks "Analyze"                               │
│  └─ Browser sends POST request with image               │
└────────────────────┬────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────────────────┐
│  NETWORK                                                │
│  POST /predict HTTP/1.1                                 │
│  Content-Type: multipart/form-data                      │
│  [Image file binary data]                               │
└────────────────────┬────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────────────────┐
│  SERVER SIDE (FastAPI)                                  │
│  ├─ Receives request                                    │
│  ├─ Extracts image file                                 │
│  ├─ Passes to predict() function                        │
│  └─ Function processes...                               │
└────────────────────┬────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────────────────┐
│  IMAGE PROCESSING (preprocess_image function)           │
│  ├─ Load image from bytes                               │
│  ├─ Convert to RGB format                               │
│  ├─ Resize to 224×224                                   │
│  ├─ Normalize values (-1 to 1)                          │
│  ├─ Add batch dimension                                 │
│  └─ Return processed array                              │
└────────────────────┬────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────────────────┐
│  MODEL PREDICTION (Neural Network)                      │
│  ├─ Input: 224×224 image                                │
│  ├─ Passes through layers                               │
│  ├─ Extracts features                                   │
│  ├─ Runs through trained weights                        │
│  ├─ Calculates probabilities for 7 diseases             │
│  └─ Output: [0.05, 0.92, 0.02, 0.01, 0, 0, 0]         │
└────────────────────┬────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────────────────┐
│  QUALITY CHECKS                                         │
│  ├─ Check confidence level                              │
│  ├─ Check image quality                                 │
│  ├─ Check prediction clarity                            │
│  ├─ Detect non-fish images                              │
│  └─ Generate quality metrics                            │
└────────────────────┬────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────────────────┐
│  GENERATE MESSAGE                                       │
│  ├─ Look up disease in dictionary                       │
│  ├─ Create helpful message                              │
│  ├─ Include treatment info                              │
│  └─ Add warnings if needed                              │
└────────────────────┬────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────────────────┐
│  COMPILE RESULTS                                        │
│  ├─ Disease name: "Red disease"                         │
│  ├─ Confidence: 92%                                     │
│  ├─ All 7 predictions                                   │
│  ├─ Quality metrics                                     │
│  ├─ Message: "Treatment needed..."                      │
│  └─ Is fish?: true                                      │
└────────────────────┬────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────────────────┐
│  RETURN JSON RESPONSE                                   │
│  FastAPI converts dict to JSON                          │
│  {"success": true, "predicted_class": "Red disease", ...}
└────────────────────┬────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────────────────┐
│  NETWORK                                                │
│  HTTP/1.1 200 OK                                        │
│  Content-Type: application/json                         │
│  [JSON response body]                                   │
└────────────────────┬────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────────────────┐
│  USER SIDE (Browser)                                    │
│  ├─ Receives JSON response                              │
│  ├─ JavaScript parses it                                │
│  ├─ Updates HTML with results                           │
│  └─ User sees: "Red disease - 92% confident"            │
└─────────────────────────────────────────────────────────┘
```

---

## 📝 Code Structure Summary

**File: `main.py`**

```python
# Import libraries
from fastapi import FastAPI
import tensorflow as tf
from PIL import Image

# Create app
app = FastAPI(title="Fish Disease Detection API")

# 1. LOAD MODEL (happens once on startup)
def load_model():
    model = keras.models.load_model("inceptionv3_fish_final.h5")
    return model

# 2. PROCESS IMAGE (convert user image to model format)
def preprocess_image(image):
    # Resize, normalize, format
    return processed_image

# 3. PREDICT (run model)
predictions = model.predict(processed_image)

# 4. QUALITY CHECK (is this valid?)
is_fish = validate_image_quality(predictions)

# 5. GENERATE MESSAGE (helpful text)
message = get_disease_message(disease, confidence)

# 6. DEFINE ENDPOINTS (create API paths)
@app.post("/predict")
async def predict(file):
    # All above steps happen here
    return results

# 7. START SERVER (listen for requests)
if __name__ == "__main__":
    uvicorn.run(app, port=8000)
```

---

## 🔧 How to Use the API

### Method 1: Web Interface

```
1. Open browser: http://localhost:8000
2. Drag image into upload box
3. Click "Analyze"
4. See results
```

### Method 2: Python Code

```python
import requests
from io import BytesIO
from PIL import Image

# Open image
image = Image.open("fish.jpg")

# Convert to bytes
image_bytes = BytesIO()
image.save(image_bytes, format='JPEG')
image_bytes.seek(0)

# Send to API
response = requests.post(
    "http://localhost:8000/predict",
    files={"file": ("fish.jpg", image_bytes, "image/jpeg")}
)

# Get results
results = response.json()
print(f"Disease: {results['predicted_class']}")
print(f"Confidence: {results['confidence_percentage']}")
```

### Method 3: cURL Command

```bash
curl -X POST "http://localhost:8000/predict" \
  -H "accept: application/json" \
  -F "file=@fish.jpg"
```

### Method 4: Swagger UI

```
Open: http://localhost:8000/docs
- Click on /predict endpoint
- Click "Try it out"
- Upload image
- Click "Execute"
- See results
```

---

## 🎯 Key Concepts Summary

| Concept | What it is | Why it matters |
|---------|-----------|----------------|
| **Model** | Trained neural network | Has learned patterns of diseases |
| **FastAPI** | Web framework | Makes model accessible via web |
| **Endpoint** | URL path | Different URLs do different things |
| **Preprocessing** | Image conversion | Makes image right format for model |
| **Prediction** | Model output | The disease diagnosis |
| **JSON** | Data format | How we send results back |
| **Uvicorn** | Server | Actually listens and responds |

---

## 🔗 Everything Connected

```
┌─────────────────────┐
│ inceptionv3_fish    │
│ _final.h5 (Model)   │
└──────────┬──────────┘
           │ (loaded by)
           ↓
┌──────────────────────────────┐
│ Python Code (main.py)        │
│ ├─ load_model()              │
│ ├─ preprocess_image()        │
│ ├─ predict()                 │
│ └─ get_disease_message()     │
└──────────┬───────────────────┘
           │ (powered by)
           ↓
┌──────────────────────────────┐
│ FastAPI Framework            │
│ ├─ @app.get("/")             │
│ ├─ @app.post("/predict")     │
│ ├─ @app.get("/health")       │
│ └─ @app.get("/classes")      │
└──────────┬───────────────────┘
           │ (served by)
           ↓
┌──────────────────────────────┐
│ Uvicorn Server               │
│ Listening on port 8000       │
└──────────┬───────────────────┘
           │ (displays)
           ↓
┌──────────────────────────────┐
│ Web Interface                │
│ (HTML + CSS + JavaScript)    │
└──────────┬───────────────────┘
           │ (shown to)
           ↓
┌──────────────────────────────┐
│ USER                         │
│ ├─ Uploads image             │
│ ├─ Sees results              │
│ └─ Gets diagnosis            │
└──────────────────────────────┘
```

---

## ✅ Summary

**The API is generated in these steps:**

1. ✅ Load pre-trained model (`.h5` file)
2. ✅ Create web framework (FastAPI)
3. ✅ Define endpoints (URL paths)
4. ✅ Add image processing (convert images)
5. ✅ Add prediction logic (run model)
6. ✅ Add quality checks (validate results)
7. ✅ Generate messages (helpful text)
8. ✅ Create web UI (HTML/CSS/JS)
9. ✅ Start server (Uvicorn)
10. ✅ User uploads → Model predicts → Results shown

**Result:** A complete, working API that anyone can use! 🎉

---

## 🚀 Next Steps

Want to:
- **Learn more?** Read TECHNICAL_DOCUMENTATION.md
- **Deploy it?** Read QUICKSTART.md
- **Modify it?** Check main.py and edit endpoints
- **Understand ML?** Search for "transfer learning"
- **Use the API?** Go to http://localhost:8000

---

**Status**: ✅ Complete Guide  
**Last Updated**: April 16, 2026
