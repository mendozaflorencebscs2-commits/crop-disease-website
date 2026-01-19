# AgriDiagnose - Quick Start Guide

## What's Included

Your AgriDiagnose system now has a complete backend with:

✅ **Database Layer** - SQLAlchemy ORM models for all entities
✅ **API Backend** - FastAPI with REST endpoints
✅ **ML Services** - Disease prediction and rule engine
✅ **Image Processing** - Preprocessing and validation utilities
✅ **User Management** - Authentication and user profiles
✅ **Diagnosis System** - Complete diagnosis tracking
✅ **Recommendation Engine** - Expert system for treatment advice
✅ **Statistics & Reporting** - Analytics and data tracking

## Getting Started (5 Minutes)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Quick Start (Windows)
```bash
startup.bat
```

### 2. Quick Start (Linux/macOS)
```bash
chmod +x startup.sh
./startup.sh
```

### 3. Manual Start (If scripts don't work)

**Terminal 1 - Backend API**:
```bash
python -m uvicorn app.api:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 - Frontend UI**:
```bash
streamlit run app/main.py
```

### 4. Access the Application

- **Frontend**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

---

## File Structure Overview

```
app/
├── api.py                          # ⭐ FastAPI backend (main backend file)
├── main.py                         # Streamlit frontend entry point
│
├── database/                       # 🗄️ Database layer
│   ├── __init__.py                # DB initialization & connection
│   └── models.py                  # SQLAlchemy ORM models
│
├── services/                       # 🔧 Business logic
│   ├── predictor.py               # ML model predictions
│   └── rule_engine.py             # Disease recommendations
│
├── preprocessing/                  # 📸 Image handling
│   └── image_utils.py             # Image validation & processing
│
├── utils/                          # 🛠️ Utilities
│   ├── __init__.py
│   └── helpers.py                 # Authentication, helpers
│
├── rules/                          # 📋 Configuration
│   └── desease_rules.json          # Disease information database
│
└── models/                         # 🤖 ML Models
    └── desease_model.h5           # Trained neural network
```

---

## Key Backend Components

### 1. Database (SQLAlchemy)
**File**: `app/database/models.py`
- User profiles and authentication
- Diagnosis records with predictions
- Crop and disease information
- Feedback and ratings

**Usage**:
```python
from app.database import get_db
from app.database.models import User, Diagnosis

# Get database session
db = next(get_db())
users = db.query(User).all()
```

### 2. Disease Predictor
**File**: `app/services/predictor.py`
- Loads pre-trained TensorFlow model
- Preprocesses crop images
- Returns top 3 disease predictions with confidence scores

**Usage**:
```python
from app.services.predictor import predict_disease

result = predict_disease("path/to/image.jpg")
print(result["predictions"][0])  # Top prediction
```

### 3. Rule Engine
**File**: `app/services/rule_engine.py`
- Provides disease information (symptoms, treatments)
- Generates smart recommendations
- Calculates urgency levels
- Returns next steps for farmers

**Usage**:
```python
from app.services.rule_engine import get_recommendation

rec = get_recommendation("Tomato Late Blight", 0.95)
print(rec["treatments"])  # Recommended treatments
print(rec["urgency"])     # Urgency message
```

### 4. FastAPI Backend
**File**: `app/api.py`
- RESTful API endpoints
- User registration & login
- Image upload and diagnosis
- Disease information retrieval
- User feedback collection
- System statistics

### 5. Image Processing
**File**: `app/preprocessing/image_utils.py`
- Validates image format and size
- Resizes and normalizes images
- Enhances image quality
- Creates thumbnails
- Manages image storage

### 6. Disease Rules Database
**File**: `app/rules/desease_rules.json`
- Comprehensive disease information
- Symptoms for each disease
- Treatment options
- Prevention methods
- Severity classifications

### 7. Helper Functions
**File**: `app/utils/helpers.py`
- Password hashing and verification
- JWT token generation
- Email/username validation
- Statistics calculations
- Date/time formatting

---

## API Quick Reference

### User Registration
```bash
curl -X POST http://localhost:8000/api/users/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "farmer1",
    "email": "farmer@example.com",
    "password": "secure123",
    "full_name": "John Farmer"
  }'
```

### User Login
```bash
curl -X POST http://localhost:8000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "farmer1",
    "password": "secure123"
  }'
```

### Predict Disease
```bash
curl -X POST http://localhost:8000/api/diagnosis/predict \
  -H "Authorization: Bearer <TOKEN>" \
  -F "file=@tomato_leaf.jpg" \
  -F "crop_id=1" \
  -F "user_id=1"
```

### Get Diseases
```bash
curl http://localhost:8000/api/diseases
```

### Get Statistics
```bash
curl http://localhost:8000/api/statistics/overview
```

---

## Database Schema

### Users
```
id | username | email | password_hash | full_name | role | location | farm_size | ...
```

### Diagnoses
```
id | user_id | crop_id | image_path | predicted_disease | model_confidence | status | ...
```

### Crops
```
id | name | scientific_name | description | common_diseases
```

### Diseases
```
id | name | description | symptoms | treatments | prevention | severity
```

---

## Configuration

Edit these files to customize:

**`config.py`** - Application settings
```python
DATABASE_URL = "sqlite:///./app/database/crop_desease.db"
MODEL_PATH = "app/models/desease_model.h5"
API_PORT = 8000
```

**`.env`** - Environment variables
```
DATABASE_URL=sqlite:///./app/database/crop_desease.db
SECRET_KEY=your-secret-key
```

---

## Common Tasks

### Initialize Fresh Database
```bash
python -m app.database
```

### Add New Disease Rules
Edit `app/rules/desease_rules.json` and add:
```json
{
  "disease_name": {
    "description": "...",
    "severity": "mild|moderate|severe",
    "symptoms": ["symptom1", "symptom2"],
    "treatments": ["treatment1", "treatment2"],
    "prevention": ["prevention1", "prevention2"]
  }
}
```

### Run API Only (Backend)
```bash
python -m uvicorn app.api:app --host 0.0.0.0 --port 8000
```

### Run Frontend Only (Streamlit)
```bash
streamlit run app/main.py
```

### Access API Documentation
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## Testing

### Test Prediction API
```python
import requests

# Test diagnosis prediction
files = {"file": open("test_image.jpg", "rb")}
data = {"crop_id": 1, "user_id": 1}
response = requests.post(
    "http://localhost:8000/api/diagnosis/predict",
    files=files,
    data=data
)
print(response.json())
```

### Test User Registration
```python
import requests

data = {
    "username": "testuser",
    "email": "test@example.com",
    "password": "test123",
    "full_name": "Test User"
}
response = requests.post(
    "http://localhost:8000/api/users/register",
    json=data
)
print(response.json())
```

---

## Troubleshooting

### Port Already in Use
```bash
# Find process using port 8000
lsof -i :8000
# Kill process (macOS/Linux)
kill -9 <PID>
```

### Model Not Loading
- Check `MODEL_PATH` in `config.py`
- Ensure `desease_model.h5` exists
- Verify TensorFlow installation

### Database Error
```bash
# Reinitialize database
python -m app.database
```

### Import Errors
```bash
# Reinstall requirements
pip install -r requirements.txt --force-reinstall
```

---

## Next Steps

1. **Deploy**: Set up on a server or cloud platform
2. **Scale**: Add more crops and diseases
3. **Enhance**: Train custom models for your region
4. **Integrate**: Connect with mobile apps or IoT devices
5. **Extend**: Add SMS/email notifications
6. **Monitor**: Set up logging and monitoring

---

## Useful Commands

```bash
# Check backend health
curl http://localhost:8000/health

# List all endpoints
curl http://localhost:8000/openapi.json

# Get database statistics
curl http://localhost:8000/api/statistics/overview

# Stream logs
tail -f app.log

# Format code
black app/

# Run tests
pytest tests/

# Generate requirements
pip freeze > requirements.txt
```

---

## Documentation Files

- **README.md** - Complete project overview
- **API_DOCUMENTATION.md** - Detailed API reference
- **QUICKSTART.md** - This file
- **config.py** - Configuration options

---

## Support

- 📧 Email: support@agridiagnose.com
- 🐛 Bug Reports: GitHub Issues
- 💬 Questions: See documentation
- 📚 API Docs: http://localhost:8000/docs

---

## Performance Tips

1. **Caching**: API responses are fast, cache disease rules
2. **Batch Processing**: Process multiple images efficiently
3. **Image Size**: Smaller images process faster
4. **Database**: Use indexes for frequent queries

---

**Version**: 1.0.0
**Status**: Production Ready ✅
**Last Updated**: January 2026
