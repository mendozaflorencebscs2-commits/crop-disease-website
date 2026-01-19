# AgriDiagnose - Complete Backend Documentation Index

## 🎯 Start Here

**New to the system?** Start with: [QUICKSTART.md](QUICKSTART.md) (5 minutes)

**Want full details?** Read: [README.md](README.md) (20 minutes)

**Need API reference?** Check: [API_DOCUMENTATION.md](API_DOCUMENTATION.md) (30 minutes)

**Deploying?** Follow: [DEPLOYMENT.md](DEPLOYMENT.md) (varies)

---

## 📚 Documentation Files

### Getting Started
1. **[QUICKSTART.md](QUICKSTART.md)** ⭐
   - 5-minute quick start
   - What's included
   - Common tasks
   - Troubleshooting basics

2. **[README.md](README.md)** 📖
   - Complete project overview
   - Installation steps
   - Running the application
   - System architecture
   - Feature list

3. **[BACKEND_SUMMARY.md](BACKEND_SUMMARY.md)** 📋
   - What was built
   - Files created
   - Features implemented
   - Database schema
   - API endpoints list

### Development & Usage
4. **[API_DOCUMENTATION.md](API_DOCUMENTATION.md)** 🔌
   - Complete API reference
   - All endpoints documented
   - Request/response examples
   - Error handling
   - Best practices
   - Python code examples

### Deployment
5. **[DEPLOYMENT.md](DEPLOYMENT.md)** 🚀
   - Docker deployment
   - Cloud deployment (4 platforms)
   - Production configuration
   - Performance optimization
   - Monitoring & logging
   - Backup strategies

---

## 📁 Project Structure

```
crop-disease-website/
│
├── 📋 Documentation
│   ├── README.md                 ← Start here for overview
│   ├── QUICKSTART.md            ← Fast track (5 min)
│   ├── API_DOCUMENTATION.md     ← API reference
│   ├── DEPLOYMENT.md            ← Deployment guide
│   ├── BACKEND_SUMMARY.md       ← What was built
│   └── INDEX.md                 ← This file
│
├── 🔧 Configuration
│   ├── config.py                ← App configuration
│   ├── requirements.txt         ← Python packages
│   └── .env.example             ← Environment template
│
├── 🚀 Scripts
│   ├── startup.bat              ← Windows launcher
│   └── startup.sh               ← Linux/Mac launcher
│
├── 🔨 Application Code
│   └── app/
│       ├── api.py               ⭐ Main FastAPI backend (15+ endpoints)
│       ├── main.py              ← Streamlit frontend entry point
│       │
│       ├── 🗄️ database/
│       │   ├── __init__.py       ← DB initialization
│       │   └── models.py         ← SQLAlchemy ORM models
│       │
│       ├── 🔧 services/
│       │   ├── predictor.py      ← ML model predictions
│       │   └── rule_engine.py    ← Disease recommendations
│       │
│       ├── 📸 preprocessing/
│       │   └── image_utils.py    ← Image processing
│       │
│       ├── 🛠️ utils/
│       │   ├── __init__.py
│       │   └── helpers.py        ← Auth, utilities
│       │
│       ├── 📋 rules/
│       │   └── desease_rules.json ← Disease database
│       │
│       ├── 🤖 models/
│       │   └── desease_model.h5   ← ML model
│       │
│       └── 📁 pages/             ← Streamlit pages
│           ├── Home.py
│           ├── Diagnosis.py
│           ├── Dashboard.py
│           ├── Knowledge_Base.py
│           ├── Farmer_Community.py
│           └── About.py
│
└── 📊 Data
    └── database/
        └── crop_desease.db      ← SQLite database
```

---

## 🔑 Key Files Explained

### Backend Core
- **app/api.py** - Main FastAPI application with all REST endpoints
- **app/database/models.py** - Database schema definitions
- **app/services/predictor.py** - ML model integration
- **app/services/rule_engine.py** - Recommendation logic

### Configuration
- **config.py** - Centralized configuration
- **requirements.txt** - Package dependencies

### Frontend Integration
- **app/main.py** - Streamlit entry point
- **app/pages/** - Individual page implementations

---

## 🚀 Quick Reference

### Start Application

**Windows**:
```bash
startup.bat
```

**Linux/Mac**:
```bash
./startup.sh
```

**Manual**:
```bash
# Backend (Terminal 1)
python -m uvicorn app.api:app --host 0.0.0.0 --port 8000 --reload

# Frontend (Terminal 2)
streamlit run app/main.py
```

### Access Points
- Frontend: http://localhost:8501
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Common API Calls

```bash
# Register
curl -X POST http://localhost:8000/api/users/register \
  -H "Content-Type: application/json" \
  -d '{"username":"user1","email":"user@example.com","password":"pass123"}'

# Login
curl -X POST http://localhost:8000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{"username":"user1","password":"pass123"}'

# Predict Disease
curl -X POST http://localhost:8000/api/diagnosis/predict \
  -F "file=@image.jpg" -F "crop_id=1" -F "user_id=1"

# Get Diseases
curl http://localhost:8000/api/diseases

# Statistics
curl http://localhost:8000/api/statistics/overview
```

---

## 📊 What You Have

### Database (6 Tables)
- Users - Farmer profiles
- Diagnoses - Diagnosis records
- Crops - Crop types
- Diseases - Disease information
- Feedback - User ratings
- Knowledge - Educational content

### API (15+ Endpoints)
- User registration & login
- Disease prediction
- Diagnosis management
- Crop & disease queries
- Feedback collection
- Statistics

### Services
- ML model prediction
- Rule-based recommendations
- Image processing
- Database operations
- Authentication

---

## 🔧 Installation

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Initialize database
python -m app.database

# 3. Run application
python -m uvicorn app.api:app --host 0.0.0.0 --port 8000
streamlit run app/main.py
```

---

## 🛠️ Common Tasks

### Add a new disease rule
Edit `app/rules/desease_rules.json` and add disease entry

### Train custom model
See `app/models/model_training.py` as reference

### Change database
Update `DATABASE_URL` in `config.py` or `.env`

### Deploy to cloud
Follow steps in `DEPLOYMENT.md`

### Check API health
```bash
curl http://localhost:8000/health
```

### View API documentation
Visit http://localhost:8000/docs

---

## 📖 Reading Guide by Role

### For Frontend Developer
1. Read: QUICKSTART.md
2. Check: app/main.py structure
3. Review: API endpoints in API_DOCUMENTATION.md

### For Backend Developer
1. Start: BACKEND_SUMMARY.md
2. Deep dive: app/api.py code
3. Reference: API_DOCUMENTATION.md

### For DevOps/Deployment
1. Read: DEPLOYMENT.md
2. Check: Docker files
3. Review: config.py options

### For System Admin
1. Overview: README.md
2. Deployment: DEPLOYMENT.md
3. Monitoring: DEPLOYMENT.md monitoring section

---

## 🐛 Troubleshooting

**Port in use**:
```bash
lsof -i :8000
kill -9 <PID>
```

**Import errors**:
```bash
pip install -r requirements.txt --force-reinstall
```

**Database locked**:
```bash
python -m app.database
```

**Model not found**:
- Check MODEL_PATH in config.py
- Verify desease_model.h5 exists

More help: See QUICKSTART.md troubleshooting section

---

## 📚 External Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [TensorFlow Keras](https://keras.io/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Docker Documentation](https://docs.docker.com/)

---

## ✅ Checklist for First Run

- [ ] Install Python 3.8+
- [ ] Clone/download project
- [ ] Install requirements: `pip install -r requirements.txt`
- [ ] Read QUICKSTART.md
- [ ] Run startup script or manual commands
- [ ] Access frontend at http://localhost:8501
- [ ] View API docs at http://localhost:8000/docs
- [ ] Register a test user
- [ ] Try uploading a test image
- [ ] Check diagnosis results

---

## 🆘 Need Help?

1. **Quick answers**: QUICKSTART.md
2. **API usage**: API_DOCUMENTATION.md
3. **Deployment**: DEPLOYMENT.md
4. **Full details**: README.md
5. **Errors**: QUICKSTART.md Troubleshooting
6. **Architecture**: BACKEND_SUMMARY.md

---

## 📞 Support

- Email: support@agridiagnose.com
- Documentation: All .md files
- API Docs: http://localhost:8000/docs
- GitHub Issues: [Report bugs]

---

## 🎓 Learning Path

### Beginner (Day 1)
1. QUICKSTART.md - 5 min
2. README.md - 15 min
3. Run the app - 10 min
4. Try registering a user - 5 min

### Intermediate (Day 2-3)
1. BACKEND_SUMMARY.md - 20 min
2. API_DOCUMENTATION.md - 30 min
3. Explore app/api.py code - 30 min
4. Make API calls with curl/Python - 30 min

### Advanced (Day 4-7)
1. Understand database schema - 30 min
2. Study predictor.py - 30 min
3. Learn rule_engine.py - 30 min
4. Setup database migrations - 1 hour
5. Configure for production - 1 hour
6. Deploy to cloud - 2-4 hours

---

## 📈 Performance Tips

1. Use thumbnails for displayed images
2. Cache disease rules
3. Index frequently queried columns
4. Use PostgreSQL for production
5. Enable API response compression
6. Monitor database queries

---

## 🔐 Security Reminders

- Change SECRET_KEY in production
- Use HTTPS/SSL certificates
- Set strong database passwords
- Keep dependencies updated
- Enable CORS carefully
- Validate all inputs
- Use environment variables for secrets

---

## 📝 File Modifications Made

- ✅ requirements.txt - Added backend packages
- ✅ README.md - Complete rewrite with full docs
- ✅ app/api.py - Complete backend implementation
- ✅ app/database/models.py - Database schema
- ✅ app/database/__init__.py - DB management
- ✅ app/services/predictor.py - ML integration
- ✅ app/services/rule_engine.py - Recommendations
- ✅ app/preprocessing/image_utils.py - Image ops
- ✅ app/utils/helpers.py - Utilities
- ✅ app/rules/desease_rules.json - Disease DB
- ✅ config.py - Configuration

---

## 🎉 You Now Have

A **production-ready** crop disease detection system with:
- ✅ Complete backend API
- ✅ Database with 6 tables
- ✅ ML model integration
- ✅ Authentication system
- ✅ 15+ REST endpoints
- ✅ Comprehensive documentation
- ✅ Deployment guides
- ✅ Docker support

---

**Status**: ✅ COMPLETE AND OPERATIONAL

**Next Step**: Follow QUICKSTART.md to run the application!

---

**Version**: 1.0.0
**Created**: January 2026
**Last Updated**: January 2026
