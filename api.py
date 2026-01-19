"""
Simple FastAPI Backend without authentication requirements
"""
from fastapi import FastAPI, HTTPException, File, UploadFile, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import Optional
import os
import sys
import time
from datetime import datetime
import uvicorn

# Add paths
sys.path.append(str(os.path.dirname(__file__)))
sys.path.append(str(os.path.join(os.path.dirname(__file__), "services")))

from config import (
    API_HOST, API_PORT, API_RELOAD, API_WORKERS,
    MODEL_PATH, CLASS_MAPPING_PATH,
    MODEL_CONFIDENCE_THRESHOLD, CORS_ORIGINS
)
from database import get_db, Diagnosis
from services.predictor import DiseasePredictor

# Create FastAPI app
app = FastAPI(
    title="AgriDiagnose API",
    description="Plant Disease Detection API",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize predictor
predictor = None

def load_predictor():
    """Load AI predictor"""
    global predictor
    if predictor is None:
        try:
            predictor = DiseasePredictor()
            print("AI model loaded successfully")
        except Exception as e:
            print(f"Failed to load AI model: {e}")
            predictor = None
    return predictor

# Health check
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.utcnow()}

# Disease prediction endpoint (no auth required)
@app.post("/api/diagnosis/predict")
async def predict_disease(
    file: UploadFile = File(...),
    crop_id: int = 1,
    user_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Predict disease from uploaded image"""
    global predictor
    
    # Load predictor if not loaded
    if predictor is None:
        load_predictor()
    
    if predictor is None:
        raise HTTPException(
            status_code=503,
            detail="AI model is not available"
        )
    
    try:
        # Validate and save file
        from config_unified import UPLOAD_DIR, IMAGE_MAX_SIZE, ALLOWED_EXTENSIONS
        
        # Check file size
        file_content = await file.read()
        if len(file_content) > IMAGE_MAX_SIZE:
            raise HTTPException(
                status_code=413,
                detail="File too large"
            )
        
        # Check file extension
        file_ext = os.path.splitext(file.filename)[1].lower()
        if file_ext not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported file extension: {file_ext}"
            )
        
        # Save file
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_{file.filename}"
        file_path = UPLOAD_DIR / filename
        
        with open(file_path, "wb") as buffer:
            buffer.write(file_content)
        
        # Make prediction
        result = predictor.predict(str(file_path), MODEL_CONFIDENCE_THRESHOLD)
        
        # Save to database (optional)
        if user_id and result.get('status') in ['success', 'low_confidence']:
            diagnosis = Diagnosis(
                user_id=user_id,
                crop_id=crop_id,
                image_path=str(file_path),
                predicted_disease=result['predictions'][0]['class'] if result.get('predictions') else None,
                model_confidence=result['predictions'][0]['confidence'] if result.get('predictions') else None,
                status=result.get('status', 'failed')
            )
            db.add(diagnosis)
            db.commit()
        
        return {
            "status": "success",
            "diagnosis_id": diagnosis.id if user_id else None,
            "prediction": result,
            "timestamp": datetime.utcnow(),
            "message": "Analysis completed successfully"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Prediction error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# Get diseases
@app.get("/api/diseases")
async def get_diseases(db: Session = Depends(get_db)):
    """Get all diseases"""
    try:
        from database_unified import Disease
        diseases = db.query(Disease).all()
        return {"diseases": diseases, "total": len(diseases)}
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# Get diagnosis history (no auth required)
@app.get("/api/diagnosis/history")
async def get_diagnosis_history(db: Session = Depends(get_db)):
    """Get diagnosis history"""
    try:
        diagnoses = db.query(Diagnosis).order_by(Diagnosis.created_at.desc()).limit(50).all()
        
        history = []
        for diagnosis in diagnoses:
            history.append({
                "id": diagnosis.id,
                "image_path": diagnosis.image_path,
                "predicted_disease": diagnosis.predicted_disease,
                "confidence": diagnosis.model_confidence,
                "status": diagnosis.status,
                "created_at": diagnosis.created_at
            })
        
        return {"history": history, "total": len(history)}
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AgriDiagnose API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "health": "/health",
            "predict": "/api/diagnosis/predict",
            "history": "/api/diagnosis/history",
            "diseases": "/api/diseases"
        }
    }

# Run server
def run_server():
    """Run the FastAPI server"""
    # Initialize database
    from database import init_database
    init_database()
    
    # Load AI model
    load_predictor()
    
    print(f"🚀 Starting AgriDiagnose API Server...")
    print(f"📍 Host: {API_HOST}")
    print(f"🌐 Port: {API_PORT}")
    print(f"🔗 API Docs: http://{API_HOST}:{API_PORT}/docs")
    
    uvicorn.run(
        "api:app",
        host=API_HOST,
        port=API_PORT,
        reload=API_RELOAD,
        workers=API_WORKERS,
        log_level="info"
    )

if __name__ == "__main__":
    run_server()
