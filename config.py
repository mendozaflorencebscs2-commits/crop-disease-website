"""
Unified Configuration for Multi-Platform Plant Disease Detection
"""
import os
from pathlib import Path
from typing import Optional

# Base Configuration
BASE_DIR = Path(__file__).parent.absolute()
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "app" / "models"
DATABASE_DIR = BASE_DIR / "data"
UPLOAD_DIR = BASE_DIR / "data" / "uploads"
LOGS_DIR = BASE_DIR / "logs"

# Create directories
for directory in [DATA_DIR, MODELS_DIR, DATABASE_DIR, UPLOAD_DIR, LOGS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Database Configuration
DATABASE_URL = f"sqlite:///{DATABASE_DIR}/agriagnose.db"
DATABASE_ECHO = False

# API Configuration
API_HOST = "0.0.0.0"
API_PORT = 8000
API_RELOAD = True
API_WORKERS = 1

# Security Configuration
SECRET_KEY = "your-secret-key-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Model Configuration
MODEL_PATH = MODELS_DIR / "desease_model.h5"
CLASS_MAPPING_PATH = MODELS_DIR / "class_mapping.json"
MODEL_CONFIDENCE_THRESHOLD = 0.3

# Image Processing
IMAGE_MAX_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif'}
IMAGE_TARGET_SIZE = (224, 224)

# Streamlit Configuration
STREAMLIT_HOST = "localhost"
STREAMLIT_PORT = 8501
STREAMLIT_DEBUG = False

# Desktop App Configuration
DESKTOP_TITLE = "AgriDiagnose Desktop"
DESKTOP_GEOMETRY = "1200x800"
DESKTOP_THEME = "clam"

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_MAX_BYTES = 10 * 1024 * 1024  # 10MB

# Disease Classes (exact same as original)
DISEASE_CLASSES = [
    "Tomato_healthy",
    "Tomato_Early_blight", 
    "Tomato_Late_blight",
    "Tomato_Leaf_Mold",
    "Tomato_Powdery_mildew",
    "Tomato_Septoria_leaf_spot",
    "Tomato_Spider_mites",
    "Tomato_Target_Spot",
    "Tomato_Yellow_Leaf_Curl_Virus"
]

# UI Configuration (preserve exact design)
UI_CONFIG = {
    "primary_color": "#2E8B57",
    "secondary_color": "#3CB371", 
    "success_color": "#28a745",
    "warning_color": "#ffc107",
    "error_color": "#dc3545",
    "background_color": "#f8f9fa",
    "card_background": "#ffffff",
    "text_color": "#1a1a1a",
    "border_radius": "10px",
    "font_family": "Arial, sans-serif"
}

# API Endpoints (exact same as original)
API_ENDPOINTS = {
    "health": "/health",
    "predict": "/api/diagnosis/predict",
    "history": "/api/diagnosis/history",
    "users": "/api/users",
    "auth": "/api/auth/token"
}

# Database Models (exact same structure)
DATABASE_MODELS = {
    "users": "users",
    "diagnoses": "diagnoses",
    "crops": "crops",
    "diseases": "diseases",
    "treatments": "treatments",
    "recommendations": "recommendations"
}

# Environment Detection
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
IS_DEVELOPMENT = ENVIRONMENT == "development"
IS_PRODUCTION = ENVIRONMENT == "production"

# CORS Configuration
CORS_ORIGINS = [
    "http://localhost:8501",
    "http://localhost:8502", 
    "http://localhost:8503",
    "http://localhost:8504",
    "http://localhost:8505",
    "http://localhost:8506",
    "http://127.0.0.1:8501",
    "http://127.0.0.1:8502",
    "http://127.0.0.1:8503",
    "http://127.0.0.1:8504",
    "http://127.0.0.1:8505",
    "http://127.0.0.1:8506"
]

if IS_PRODUCTION:
    CORS_ORIGINS = ["https://yourdomain.com"]
