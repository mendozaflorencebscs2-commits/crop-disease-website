# AgriDiagnose - Deployment Guide

## Deployment Options

This guide covers deployment to various platforms.

---

## Local Development

### Windows
```bash
startup.bat
```

### Linux/macOS
```bash
chmod +x startup.sh
./startup.sh
```

---

## Docker Deployment

### Prerequisites
- Docker installed
- Docker Compose (optional)

### Single Container Setup

**Dockerfile**:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    libsm6 libxext6 libxrender-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Create necessary directories
RUN mkdir -p app/data/uploads app/data/processed app/data/thumbnails

# Expose ports
EXPOSE 8000 8501

# Run both services
CMD ["sh", "-c", "python -m uvicorn app.api:app --host 0.0.0.0 --port 8000 & streamlit run app/main.py --server.port=8501 --server.address=0.0.0.0"]
```

**Build and Run**:
```bash
docker build -t agridiagnose .
docker run -p 8000:8000 -p 8501:8501 agridiagnose
```

### Docker Compose Setup

**docker-compose.yml**:
```yaml
version: '3.8'

services:
  backend:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=sqlite:///./app/database/crop_desease.db
      - SECRET_KEY=your-secret-key-change-in-production
    volumes:
      - ./app/database:/app/app/database
      - ./app/data:/app/app/data
    command: python -m uvicorn app.api:app --host 0.0.0.0 --port 8000 --reload

  frontend:
    build: .
    ports:
      - "8501:8501"
    depends_on:
      - backend
    environment:
      - API_URL=http://backend:8000
    volumes:
      - ./app:/app/app
    command: streamlit run app/main.py --server.port=8501 --server.address=0.0.0.0

  database:
    image: sqlite:latest
    volumes:
      - ./app/database:/data
```

**Start Services**:
```bash
docker-compose up
```

---

## Cloud Deployment

### Heroku

**1. Create Procfile**:
```
web: gunicorn app.api:app
```

**2. Create runtime.txt**:
```
python-3.9.16
```

**3. Update requirements.txt**:
```bash
pip install gunicorn
pip freeze > requirements.txt
```

**4. Deploy**:
```bash
heroku login
heroku create agridiagnose
git push heroku main
```

### AWS (EC2)

**1. Connect to Instance**:
```bash
ssh -i key.pem ec2-user@your-instance-ip
```

**2. Install Dependencies**:
```bash
sudo yum update -y
sudo yum install python3 python3-pip -y
sudo yum install git -y
```

**3. Clone Repository**:
```bash
git clone <repository-url>
cd crop-disease-website
```

**4. Setup Virtual Environment**:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**5. Install Supervisor**:
```bash
sudo pip install supervisor
```

**6. Create Supervisor Config** (`/etc/supervisor/conf.d/agridiagnose.conf`):
```ini
[program:agridiagnose-api]
command=/home/ec2-user/crop-disease-website/venv/bin/uvicorn app.api:app --host 0.0.0.0 --port 8000
directory=/home/ec2-user/crop-disease-website
autostart=true
autorestart=true
stderr_logfile=/var/log/agridiagnose-api.err.log
stdout_logfile=/var/log/agridiagnose-api.out.log

[program:agridiagnose-frontend]
command=/home/ec2-user/crop-disease-website/venv/bin/streamlit run app/main.py --server.port=8501 --server.address=0.0.0.0
directory=/home/ec2-user/crop-disease-website
autostart=true
autorestart=true
stderr_logfile=/var/log/agridiagnose-frontend.err.log
stdout_logfile=/var/log/agridiagnose-frontend.out.log
```

**7. Start Services**:
```bash
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start agridiagnose-api
sudo supervisorctl start agridiagnose-frontend
```

### Google Cloud (App Engine)

**1. Create app.yaml**:
```yaml
runtime: python39

env: standard

entrypoint: gunicorn -b :$PORT app.api:app

env_variables:
  DATABASE_URL: "sqlite:///./crop_desease.db"

automatic_scaling:
  min_instances: 1
  max_instances: 10
```

**2. Deploy**:
```bash
gcloud app deploy
```

### Azure

**1. Create requirements.txt with gunicorn**:
```bash
pip install gunicorn
pip freeze > requirements.txt
```

**2. Create startup.sh**:
```bash
#!/bin/bash
gunicorn --bind=0.0.0.0 --workers=4 --timeout=600 app.api:app
```

**3. Deploy via Azure CLI**:
```bash
az webapp up --name agridiagnose --resource-group myResourceGroup --runtime "PYTHON:3.9"
```

---

## Production Configuration

### Environment Variables

Create `.env` file:
```bash
# Database
DATABASE_URL=postgresql://user:password@host:5432/agridiagnose

# Security
SECRET_KEY=your-very-secure-secret-key-change-this
ALGORITHM=HS256

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
API_WORKERS=4

# Logging
LOG_LEVEL=INFO

# Features
ENABLE_EMAIL_NOTIFICATIONS=True
ENABLE_API_DOCS=False  # Disable in production
```

### SSL/TLS Configuration

**Using Nginx Reverse Proxy**:

```nginx
server {
    listen 443 ssl;
    server_name agridiagnose.com;

    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;

    # Backend API
    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Frontend
    location / {
        proxy_pass http://localhost:8501;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

### Database Configuration for Production

**PostgreSQL Setup**:

```bash
# Install PostgreSQL
sudo apt-get install postgresql postgresql-contrib -y

# Create database and user
sudo -u postgres psql

postgres=# CREATE DATABASE agridiagnose;
postgres=# CREATE USER agridiagnose_user WITH PASSWORD 'secure_password';
postgres=# GRANT ALL PRIVILEGES ON DATABASE agridiagnose TO agridiagnose_user;
postgres=# \q
```

**Update .env**:
```
DATABASE_URL=postgresql://agridiagnose_user:secure_password@localhost:5432/agridiagnose
```

---

## Performance Optimization

### Database Optimization

**Add Indexes**:
```python
# In app/database/models.py
from sqlalchemy import Index

# Add to models
__table_args__ = (
    Index('idx_user_diagnoses', 'user_id', 'created_at'),
    Index('idx_diagnosis_status', 'status', 'created_at'),
)
```

### Caching

**Redis Caching**:
```python
# Install redis
pip install redis

# Configure caching
CACHE_EXPIRATION = 3600  # 1 hour
```

### Image Optimization

- Compress images before storage
- Generate thumbnails automatically
- Delete old temporary files

---

## Monitoring & Logging

### Application Logging

**Configure logging**:
```python
import logging
from logging.handlers import RotatingFileHandler

logger = logging.getLogger(__name__)
handler = RotatingFileHandler('app.log', maxBytes=10000000, backupCount=5)
logger.addHandler(handler)
```

### System Monitoring

**Use Prometheus**:
```python
from prometheus_client import Counter, Histogram

# Metrics
prediction_counter = Counter('predictions_total', 'Total predictions')
prediction_time = Histogram('prediction_duration_seconds', 'Prediction time')
```

### Health Checks

```bash
# Monitor API health
curl http://localhost:8000/health

# Set up automated monitoring (cron job)
*/5 * * * * curl -f http://localhost:8000/health || systemctl restart agridiagnose-api
```

---

## Backup & Recovery

### Database Backup

**Automated PostgreSQL Backup**:
```bash
#!/bin/bash
# backup.sh
pg_dump -U agridiagnose_user agridiagnose > backup_$(date +%Y%m%d_%H%M%S).sql
```

**Schedule with Cron**:
```bash
0 2 * * * /path/to/backup.sh  # Daily at 2 AM
```

### Image Storage Backup

```bash
# Backup uploaded images
tar -czf images_backup_$(date +%Y%m%d).tar.gz app/data/uploads/
# Store in cloud storage
aws s3 cp images_backup_*.tar.gz s3://my-backup-bucket/
```

---

## Scaling Considerations

### Horizontal Scaling

1. **Load Balancer**: Use Nginx, HAProxy, or cloud load balancer
2. **Multiple Instances**: Run multiple API and frontend instances
3. **Shared Database**: Use PostgreSQL instead of SQLite
4. **Distributed Cache**: Use Redis for session management

### Vertical Scaling

1. **CPU/Memory**: Increase server resources
2. **GPU Support**: Add GPU for faster model inference
3. **Storage**: Ensure sufficient disk space for images

---

## Security Checklist

- [ ] Change all default secrets
- [ ] Use HTTPS/SSL certificates
- [ ] Enable database authentication
- [ ] Restrict API access (CORS, IP whitelist)
- [ ] Set up firewall rules
- [ ] Regular security updates
- [ ] Enable logging and monitoring
- [ ] Regular backups
- [ ] API rate limiting
- [ ] Input validation

---

## Troubleshooting

### Common Issues

**Port Already in Use**:
```bash
# Find process
lsof -i :8000
# Kill process
kill -9 <PID>
```

**Database Connection Failed**:
```bash
# Check database service
sudo systemctl status postgresql
# Restart service
sudo systemctl restart postgresql
```

**High Memory Usage**:
```bash
# Monitor processes
top
# Check for memory leaks
ps aux | grep python
```

---

## Support

- Documentation: See README.md
- API Docs: `/docs` endpoint
- Logs: Check application logs
- Support: support@agridiagnose.com

---

**Version**: 1.0.0
**Last Updated**: January 2026
