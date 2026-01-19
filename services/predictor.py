import os
import numpy as np
import tensorflow as tf
from tensorflow import keras
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DiseasePredictor:
    def __init__(self, model_path: str, class_names_path: str, img_size: tuple = (224, 224)):
        self.model_path = model_path
        self.class_names_path = class_names_path
        self.img_size = img_size
        self.model = None
        self.class_names = []
        
    def load_model(self):
        """Load the pre-trained model"""
        try:
            if os.path.exists(self.model_path):
                self.model = keras.models.load_model(self.model_path)
                logger.info(f"Model loaded successfully from {self.model_path}")
                
                # Load class names
                if os.path.exists(self.class_names_path):
                    with open(self.class_names_path, 'r') as f:
                        self.class_names = [line.strip() for line in f.readlines()]
                    logger.info(f"Class names loaded: {len(self.class_names)} classes")
                else:
                    logger.warning(f"Class names file not found at {self.class_names_path}")
                    self.class_names = ["Unknown"] * 10  # Default fallback
            else:
                logger.warning(f"Model file not found at {self.model_path}")
                self.model = None
        except Exception as e:
            logger.error(f"Error loading model: {str(e)}")
            self.model = None
            
    def preprocess_image(self, image_path: str) -> np.ndarray:
        """Preprocess image for model prediction"""
        try:
            # Check file size first
            file_size = os.path.getsize(image_path)
            max_size = 5 * 1024 * 1024  # 5MB limit
            
            if file_size > max_size:
                raise ValueError(f"Image too large ({file_size/1024/1024:.1f}MB). Maximum size is {max_size/1024/1024:.1f}MB")
            
            # Read image with PIL for faster loading
            from PIL import Image
            img = Image.open(image_path)
            
            # Convert to RGB if needed
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Resize with PIL (faster than OpenCV)
            img = img.resize(self.img_size, Image.Resampling.LANCZOS)
            
            # Convert to numpy array and normalize
            img_array = np.array(img) / 255.0
            img_array = img_array.astype(np.float32)
            
            # Add batch dimension
            img_array = np.expand_dims(img_array, axis=0)
            
            return img_array
            
        except Exception as e:
            logger.error(f"Error preprocessing image: {str(e)}")
            raise
            
    def predict(self, image_path: str, confidence_threshold: float = 0.5) -> dict:
        """Predict disease from image"""
        if self.model is None:
            return {
                "status": "error",
                "message": "Model not loaded - cannot make predictions",
                "predictions": []
            }
            
        try:
            # Preprocess image
            processed_img = self.preprocess_image(image_path)
            
            # Make prediction with optimized settings
            predictions = self.model.predict(processed_img, verbose=0, batch_size=1)
            
            # Get top predictions (optimized)
            top_indices = np.argsort(predictions[0])[::-1][:3]
            
            results = []
            for idx in top_indices:
                confidence = float(predictions[0][idx])
                if confidence >= confidence_threshold:
                    results.append({
                        "class": self.class_names[idx],
                        "confidence": confidence,
                        "percentage": f"{confidence * 100:.2f}%"
                    })
            
            # If no predictions meet threshold, return highest confidence with warning
            if not results:
                highest_confidence = float(predictions[0][top_indices[0]])
                if highest_confidence < confidence_threshold:
                    return {
                        "status": "low_confidence",
                        "message": f"Low confidence prediction ({highest_confidence:.2f}) - below threshold ({confidence_threshold})",
                        "predictions": [{
                            "class": self.class_names[top_indices[0]],
                            "confidence": highest_confidence,
                            "percentage": f"{highest_confidence * 100:.2f}%"
                        }],
                        "model_available": True,
                        "confidence_threshold_met": False
                    }
                else:
                    results = [{
                        "class": self.class_names[top_indices[0]],
                        "confidence": highest_confidence,
                        "percentage": f"{highest_confidence * 100:.2f}%"
                    }]
            
            return {
                "status": "success",
                "predictions": results,
                "primary_prediction": results[0]["class"],
                "confidence": results[0]["confidence"],
                "model_available": True,
                "confidence_threshold_met": True
            }
            
        except Exception as e:
            logger.error(f"Error during prediction: {str(e)}")
            return {
                "status": "error",
                "message": str(e),
                "predictions": []
            }
