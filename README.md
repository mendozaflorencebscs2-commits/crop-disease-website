# 🌱 AgriDiagnose - Plant Disease Detection System

A comprehensive, multi-platform plant disease detection system with AI-powered analysis.

## 🎯 Features

- **🤖 AI Disease Detection**: TensorFlow CNN model for accurate plant disease identification
- **🌐 Multi-Platform**: Works on Windows, macOS, and Linux
- **📱 Web Interface**: Beautiful Streamlit frontend with exact UI preservation
- **🚀 RESTful API**: FastAPI backend with database integration
- **🗄️ Database**: SQLite with SQLAlchemy ORM
- **🖥️ Desktop App**: Native Tkinter application
- **📊 Analytics**: Diagnosis history and tracking
- **🔍 Real-time Processing**: Fast image analysis with confidence scoring

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- TensorFlow
- FastAPI
- Streamlit

### Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Initialize database
python database.py

# Run the system
python api.py & python -m streamlit run app/main.py
```

### Access Points
- **Frontend**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Desktop App**: `python desktop_app.py`

## 📁 Project Structure

```
crop-disease-website/
├── api.py                    # FastAPI backend
├── database.py               # Database models
├── config.py                 # Configuration
├── requirements.txt           # Dependencies
├── desktop_app.py            # Desktop application
├── main.py                   # Streamlit frontend
├── app/                      # Application modules
│   ├── models/               # AI model files
│   ├── services/             # Business logic
│   ├── pages/                # Streamlit pages
│   └── static/               # Assets
├── data/                     # Data directory
└── PlantVillage-Dataset/     # Sample dataset
```

## 🌐 API Endpoints

### Core Endpoints
- `GET /health` - Health check
- `POST /api/diagnosis/predict` - Disease prediction
- `GET /api/diagnosis/history` - Diagnosis history
- `GET /api/diseases` - Get all diseases

### Usage Example
```python
import requests

# Upload image for prediction
with open('leaf.jpg', 'rb') as f:
    files = {'file': f}
    response = requests.post('http://localhost:8000/api/diagnosis/predict', files=files)
    result = response.json()
    print(f"Disease: {result['prediction']['predictions'][0]['class']}")
    print(f"Confidence: {result['prediction']['predictions'][0]['confidence']:.2%}")
```

## 🤖 AI Model

### Supported Diseases (Tomato)
1. Tomato_healthy
2. Tomato_Early_blight
3. Tomato_Late_blight
4. Tomato_Leaf_Mold
5. Tomato_Powdery_mildew
6. Tomato_Septoria_leaf_spot
7. Tomato_Spider_mites
8. Tomato_Target_Spot
9. Tomato_Yellow_Leaf_Curl_Virus

### Model Performance
- **Architecture**: CNN with 3 convolutional blocks
- **Input Size**: 224x224 RGB images
- **Output**: 9 disease classes with confidence scores
- **Processing Time**: 2-3 seconds per image

## 🗄️ Database Schema

### Tables
- **users** - User accounts and profiles
- **crops** - Crop information
- **diseases** - Disease details and treatments
- **diagnoses** - Analysis history and results
- **treatments** - Treatment recommendations
- **recommendations** - Actionable advice

### Relationships
- Users → Diagnoses (one-to-many)
- Crops → Diagnoses (one-to-many)
- Diseases → Diagnoses (one-to-many)

## 🎨 UI Features

### Pages
1. **Home** - Dashboard with overview
2. **Diagnosis** - Image upload and analysis
3. **Dashboard** - Analytics and history
4. **Knowledge Base** - Agricultural information
5. **Community** - Farmer social features
6. **About** - System information

### Design Elements
- **Color Scheme**: Green (#2E8B57) and secondary (#3CB371)
- **Layout**: Responsive design with sidebar navigation
- **Components**: Cards, metrics, progress bars
- **Typography**: Clean, readable fonts

## 🛠️ Development

### Setup Development Environment
```bash
# Clone repository
git clone <repository-url>
cd crop-disease-website

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running Tests
```bash
# Test API
python -c "import requests; print(requests.get('http://localhost:8000/health').json())"

# Test database
python database.py

# Test frontend
python -m streamlit run app/main.py
```

### Code Structure
- **MVC Pattern**: Models, Views, Controllers
- **REST API**: FastAPI with OpenAPI documentation
- **ORM**: SQLAlchemy for database operations
- **Dependency Injection**: FastAPI's dependency system

## 📊 Supported File Formats

### Image Upload
- **Formats**: JPG, JPEG, PNG, BMP, TIFF, GIF
- **Size Limit**: 10MB maximum
- **Resolution**: Any size (auto-resized to 224x224)
- **Color**: RGB preferred

### Database
- **Engine**: SQLite (development), PostgreSQL (production)
- **Migrations**: SQLAlchemy Alembic
- **Backup**: Automatic file-based backup

## 🔒 Security

### Authentication
- **Development**: No authentication required
- **Production**: JWT-based authentication available
- **API Keys**: Configurable API key support

### Data Protection
- **File Validation**: Type and size checking
- **SQL Injection**: SQLAlchemy ORM protection
- **CORS**: Configurable cross-origin requests
- **Rate Limiting**: Request throttling available

## 🚀 Deployment

### Development
```bash
# Run both services
python api.py & python -m streamlit run app/main.py
```

### Production
```bash
# Using Gunicorn
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker api:app

# Using Docker
docker build -t agriagnose .
docker run -p 8000:8000 agriagnose
```

### Environment Variables
```bash
export DATABASE_URL="sqlite:///agriagnose.db"
export API_HOST="0.0.0.0"
export API_PORT="8000"
export SECRET_KEY="your-secret-key"
```

## 📈 Performance

### Metrics
- **API Response**: <100ms for health checks
- **Image Processing**: 2-3 seconds
- **Database Query**: <50ms for lookups
- **Memory Usage**: ~200MB total
- **CPU Usage**: Low during idle, moderate during analysis

### Optimization
- **Model Caching**: AI model loaded once
- **Connection Pooling**: Database connection reuse
- **Async Processing**: FastAPI async endpoints
- **Static Files**: Optimized asset serving

## 🐛 Troubleshooting

### Common Issues

#### "Cannot connect to API server"
```bash
# Check if API is running
curl http://localhost:8000/health

# Restart API server
python api.py
```

#### "Model not loaded"
```bash
# Check model file
ls app/models/desease_model.h5

# Re-create model
python create_working_model.py
```

#### "Database error"
```bash
# Re-initialize database
python database.py

# Check database file
ls data/agriagnose.db
```

### Logs
- **API Logs**: Console output from api.py
- **Frontend Logs**: Streamlit console
- **Database Logs**: SQLAlchemy echo (configurable)

## 🤝 Contributing

### Development Workflow
1. Fork repository
2. Create feature branch
3. Make changes
4. Add tests
5. Submit pull request

### Code Style
- **Python**: PEP 8 compliant
- **Documentation**: Docstrings for all functions
- **Testing**: Unit tests for new features
- **Commits**: Clear, descriptive messages

## 📄 License

MIT License - see LICENSE file for details

## 📞 Support

### Documentation
- **API Docs**: http://localhost:8000/docs
- **User Guide**: Built-in help system
- **Code Comments**: Comprehensive inline documentation

### Issues
- **Bug Reports**: Create GitHub issue
- **Feature Requests**: Create GitHub issue with "enhancement" label
- **Security Issues**: Private message to maintainers

---

## 🌟 Acknowledgments

- **TensorFlow Team**: For the ML framework
- **FastAPI Team**: For the web framework
- **Streamlit Team**: For the frontend framework
- **PlantVillage**: For the dataset reference
- **Open Source Community**: For various libraries and tools

---

**Made with ❤️ for farmers worldwide** 🌱🚀
