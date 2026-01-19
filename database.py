"""
Database Models for Plant Disease Detection
"""
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, Text, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
from config import DATABASE_URL, DATABASE_ECHO

# Create database engine
engine = create_engine(DATABASE_URL, echo=DATABASE_ECHO)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependency injection
def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# User Model
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(100), nullable=True)
    location = Column(String(200), nullable=True)
    farm_size = Column(String(50), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    diagnoses = relationship("Diagnosis", back_populates="user")

# Crop Model
class Crop(Base):
    __tablename__ = "crops"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=True)
    planting_season = Column(String(50), nullable=True)
    harvest_season = Column(String(50), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    diagnoses = relationship("Diagnosis", back_populates="crop")

# Disease Model
class Disease(Base):
    __tablename__ = "diseases"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    scientific_name = Column(String(200), nullable=True)
    description = Column(Text, nullable=True)
    symptoms = Column(Text, nullable=True)
    severity = Column(String(20), nullable=False)  # low, medium, high, critical
    treatment = Column(Text, nullable=True)
    prevention = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    diagnoses = relationship("Diagnosis", back_populates="disease")

# Diagnosis Model
class Diagnosis(Base):
    __tablename__ = "diagnoses"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    crop_id = Column(Integer, ForeignKey("crops.id"), nullable=True)
    disease_id = Column(Integer, ForeignKey("diseases.id"), nullable=True)
    image_path = Column(String(500), nullable=False)
    predicted_disease = Column(String(100), nullable=False)
    model_confidence = Column(Float, nullable=False)
    status = Column(String(20), nullable=False)  # pending, success, failed, low_confidence
    notes = Column(Text, nullable=True)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    altitude = Column(Float, nullable=True)
    weather_conditions = Column(String(200), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="diagnoses")
    crop = relationship("Crop", back_populates="diagnoses")
    disease = relationship("Disease", back_populates="diagnoses")

# Create all tables
def create_tables():
    """Create all database tables"""
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully")

# Database initialization
def init_database():
    """Initialize database with default data"""
    create_tables()
    
    # Add default diseases if not exists
    from config import DISEASE_CLASSES
    
    with SessionLocal() as db:
        # Check if diseases already exist
        existing_diseases = db.query(Disease).count()
        
        if existing_diseases == 0:
            print("🌱 Adding default diseases to database...")
            for disease_name in DISEASE_CLASSES:
                disease = Disease(
                    name=disease_name,
                    scientific_name=f"Scientific name for {disease_name}",
                    description=f"Description for {disease_name}",
                    symptoms=f"Symptoms for {disease_name}",
                    severity="medium",
                    treatment=f"Treatment for {disease_name}",
                    prevention=f"Prevention for {disease_name}"
                )
                db.add(disease)
            
            db.commit()
            print(f"✅ Added {len(DISEASE_CLASSES)} default diseases")
        else:
            print(f"✅ Database already has {existing_diseases} diseases")

if __name__ == "__main__":
    init_database()
