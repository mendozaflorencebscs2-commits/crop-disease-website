# AgriDiagnose Backend API Documentation

## Table of Contents
1. [Getting Started](#getting-started)
2. [Authentication](#authentication)
3. [API Endpoints](#api-endpoints)
4. [Request/Response Examples](#requestresponse-examples)
5. [Error Handling](#error-handling)
6. [Best Practices](#best-practices)

## Getting Started

### Base URL
```
http://localhost:8000
```

### Environment Variables
Create a `.env` file in the project root:
```
DATABASE_URL=sqlite:///./app/database/crop_desease.db
SECRET_KEY=your-secret-key
API_HOST=0.0.0.0
API_PORT=8000
ENABLE_EMAIL_NOTIFICATIONS=True
```

### Starting the Backend
```bash
python -m uvicorn app.api:app --host 0.0.0.0 --port 8000 --reload
```

### API Documentation
- Interactive Swagger UI: `http://localhost:8000/docs`
- ReDoc Documentation: `http://localhost:8000/redoc`

---

## Authentication

### User Registration

**Endpoint**: `POST /api/users/register`

**Parameters**:
```json
{
  "username": "john_farmer",
  "email": "john@example.com",
  "password": "securepassword123",
  "full_name": "John Farmer"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "User registered successfully",
  "user_id": 1,
  "username": "john_farmer",
  "email": "john@example.com"
}
```

### User Login

**Endpoint**: `POST /api/users/login`

**Parameters**:
```json
{
  "username": "john_farmer",
  "password": "securepassword123"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Login successful",
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "username": "john_farmer",
    "email": "john@example.com",
    "role": "farmer"
  }
}
```

### Using Authentication Token
Include token in Authorization header:
```
Authorization: Bearer <access_token>
```

---

## API Endpoints

### Health & Status

#### Health Check
**Endpoint**: `GET /health`

**Response**:
```json
{
  "status": "healthy",
  "timestamp": "2024-01-13T10:30:00",
  "service": "AgriDiagnose API"
}
```

---

### User Management

#### Get User Profile
**Endpoint**: `GET /api/users/{user_id}`

**Response**:
```json
{
  "status": "success",
  "user": {
    "id": 1,
    "username": "john_farmer",
    "email": "john@example.com",
    "full_name": "John Farmer",
    "role": "farmer",
    "location": "Hyderabad, India",
    "farm_size": 10.5,
    "created_at": "2024-01-13T10:00:00"
  }
}
```

#### Update User Profile
**Endpoint**: `PUT /api/users/{user_id}`

**Parameters**:
```json
{
  "full_name": "John Farmer",
  "location": "Hyderabad, India",
  "farm_size": 10.5
}
```

**Response**:
```json
{
  "status": "success",
  "message": "User profile updated",
  "user_id": 1
}
```

---

### Disease Diagnosis

#### Predict Disease
**Endpoint**: `POST /api/diagnosis/predict`

**Request** (multipart/form-data):
- `file`: Image file (required)
- `crop_id`: Crop ID (optional, default: 1)
- `user_id`: User ID (optional)

**Response**:
```json
{
  "status": "success",
  "diagnosis_id": 42,
  "prediction": {
    "status": "success",
    "predictions": [
      {
        "class": "Tomato Late Blight",
        "confidence": 0.95,
        "percentage": "95.00%"
      },
      {
        "class": "Tomato Early Blight",
        "confidence": 0.03,
        "percentage": "3.00%"
      },
      {
        "class": "Tomato Healthy",
        "confidence": 0.02,
        "percentage": "2.00%"
      }
    ],
    "primary_prediction": "Tomato Late Blight",
    "confidence": 0.95
  },
  "recommendation": {
    "status": "identified",
    "disease": "Tomato Late Blight",
    "confidence": "95.00%",
    "severity": "severe",
    "action_level": "immediate",
    "description": "A serious fungal disease...",
    "symptoms": [
      "Water-soaked spots on leaves and stems",
      "White fungal growth on underside of leaves",
      "Rapidly spreading lesions"
    ],
    "treatments": [
      "Apply copper fungicide immediately",
      "Use mancozeb or chlorothalonil spray",
      "Remove and destroy infected plants"
    ],
    "prevention": [
      "Use resistant varieties",
      "Avoid overhead watering",
      "Keep area well-ventilated"
    ],
    "urgency": "⚠️ URGENT: This is a severe disease. Immediate action required!",
    "next_steps": [
      "1. Isolate affected plants immediately",
      "2. Apply recommended fungicide/pesticide treatment",
      "3. Monitor surrounding plants closely"
    ]
  },
  "timestamp": "2024-01-13T10:30:00"
}
```

#### Get Diagnosis Details
**Endpoint**: `GET /api/diagnosis/{diagnosis_id}`

**Response**:
```json
{
  "status": "success",
  "diagnosis": {
    "id": 42,
    "user_id": 1,
    "crop_id": 1,
    "predicted_disease": "Tomato Late Blight",
    "confidence": 0.95,
    "status": "pending",
    "created_at": "2024-01-13T10:30:00",
    "expert_notes": null
  }
}
```

#### Get User Diagnoses
**Endpoint**: `GET /api/diagnosis/user/{user_id}`

**Response**:
```json
{
  "status": "success",
  "count": 5,
  "diagnoses": [
    {
      "id": 42,
      "disease": "Tomato Late Blight",
      "confidence": 0.95,
      "status": "pending",
      "created_at": "2024-01-13T10:30:00"
    },
    {
      "id": 41,
      "disease": "Tomato Early Blight",
      "confidence": 0.87,
      "status": "confirmed",
      "created_at": "2024-01-12T14:20:00"
    }
  ]
}
```

#### Confirm Diagnosis
**Endpoint**: `PUT /api/diagnosis/{diagnosis_id}/confirm`

**Parameters**:
```json
{
  "expert_notes": "Confirmed Late Blight. Recommend immediate fungicide application."
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Diagnosis confirmed",
  "diagnosis_id": 42
}
```

---

### Crops & Diseases

#### Get All Crops
**Endpoint**: `GET /api/crops`

**Response**:
```json
{
  "status": "success",
  "count": 6,
  "crops": [
    {
      "id": 1,
      "name": "Tomato",
      "scientific_name": "Solanum lycopersicum",
      "description": "Common vegetable crop"
    },
    {
      "id": 2,
      "name": "Potato",
      "scientific_name": "Solanum tuberosum",
      "description": "Staple crop"
    }
  ]
}
```

#### Get All Diseases
**Endpoint**: `GET /api/diseases`

**Response**:
```json
{
  "status": "success",
  "count": 9,
  "diseases": [
    {
      "id": 1,
      "name": "Tomato Early Blight",
      "description": "Common fungal disease affecting lower leaves",
      "severity": "moderate",
      "symptoms": ["Brown spots", "Yellow halo"],
      "treatments": ["Fungicide spray", "Remove infected leaves"]
    }
  ]
}
```

#### Get Disease Details
**Endpoint**: `GET /api/diseases/{disease_id}`

**Response**:
```json
{
  "status": "success",
  "disease": {
    "id": 2,
    "name": "Tomato Late Blight",
    "description": "Serious fungal disease caused by Phytophthora infestans",
    "severity": "severe",
    "symptoms": [
      "Water-soaked spots on leaves",
      "White fungal growth",
      "Rapid spread"
    ],
    "treatments": [
      "Apply copper fungicide",
      "Remove infected plants"
    ],
    "prevention": [
      "Use resistant varieties",
      "Avoid overhead watering"
    ]
  }
}
```

---

### Feedback

#### Submit Feedback
**Endpoint**: `POST /api/feedback`

**Parameters**:
```json
{
  "user_id": 1,
  "diagnosis_id": 42,
  "rating": 5,
  "comment": "Very accurate diagnosis! The treatment recommendations were helpful.",
  "helpful": true
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Feedback submitted",
  "feedback_id": 15
}
```

---

### Statistics

#### Get System Statistics
**Endpoint**: `GET /api/statistics/overview`

**Response**:
```json
{
  "status": "success",
  "statistics": {
    "total_users": 150,
    "total_diagnoses": 450,
    "total_crops": 6,
    "total_diseases": 9,
    "recent_diagnoses_count": 10,
    "timestamp": "2024-01-13T10:30:00"
  }
}
```

---

## Request/Response Examples

### Example 1: Complete Diagnosis Workflow

```python
import requests

BASE_URL = "http://localhost:8000"

# Step 1: Register User
register_data = {
    "username": "farmer_john",
    "email": "john@farm.com",
    "password": "secure123",
    "full_name": "John Smith"
}
response = requests.post(f"{BASE_URL}/api/users/register", json=register_data)
user_id = response.json()["user_id"]

# Step 2: Login
login_data = {
    "username": "farmer_john",
    "password": "secure123"
}
response = requests.post(f"{BASE_URL}/api/users/login", json=login_data)
token = response.json()["access_token"]

# Step 3: Upload Image for Diagnosis
headers = {"Authorization": f"Bearer {token}"}
files = {"file": open("tomato_leaf.jpg", "rb")}
data = {"crop_id": 1, "user_id": user_id}
response = requests.post(
    f"{BASE_URL}/api/diagnosis/predict",
    files=files,
    data=data,
    headers=headers
)
diagnosis = response.json()

# Step 4: Get Full Diagnosis Details
diagnosis_id = diagnosis["diagnosis_id"]
response = requests.get(
    f"{BASE_URL}/api/diagnosis/{diagnosis_id}",
    headers=headers
)
print(response.json())

# Step 5: Submit Feedback
feedback_data = {
    "user_id": user_id,
    "diagnosis_id": diagnosis_id,
    "rating": 5,
    "comment": "Very helpful!",
    "helpful": True
}
response = requests.post(
    f"{BASE_URL}/api/feedback",
    json=feedback_data,
    headers=headers
)
```

---

## Error Handling

### Common HTTP Status Codes

| Code | Meaning | Example |
|------|---------|---------|
| 200 | Success | Successful prediction |
| 201 | Created | User created |
| 400 | Bad Request | Invalid image file |
| 401 | Unauthorized | Invalid token |
| 404 | Not Found | Disease not found |
| 500 | Server Error | Database error |

### Error Response Format
```json
{
  "detail": "Invalid image file format"
}
```

### Example Error Responses

#### Invalid Image
```json
{
  "detail": "File is not a valid image"
}
```

#### User Not Found
```json
{
  "detail": "User not found"
}
```

#### Image Too Small
```json
{
  "detail": "Image too small. Min: 224x224"
}
```

---

## Best Practices

### 1. Authentication
- Always include the access token in the Authorization header
- Tokens expire after 30 minutes by default
- Re-login to get a new token

```
Authorization: Bearer <token>
```

### 2. Image Upload
- Use JPEG or PNG format for best compatibility
- Keep image size between 224x224 and 2048x2048 pixels
- Ensure good lighting and clear visibility of affected area
- Maximum file size: 10 MB

### 3. Error Handling
Always check the response status and handle errors gracefully:

```python
response = requests.post(url, json=data)
if response.status_code == 200:
    print("Success:", response.json())
else:
    print("Error:", response.status_code, response.text)
```

### 4. Rate Limiting
- Space out requests appropriately
- Don't send multiple rapid requests for the same image
- Batch similar requests when possible

### 5. Data Privacy
- Use HTTPS in production
- Never expose authentication tokens
- Implement proper access controls
- Follow GDPR/data protection regulations

### 6. API Response Caching
- Cache disease information as it rarely changes
- Don't repeatedly query the same diagnosis
- Use appropriate cache headers

---

## Troubleshooting

### Common Issues

**Issue**: Connection refused on localhost:8000
- **Solution**: Ensure backend is running with `uvicorn` command

**Issue**: File not found error in predictions
- **Solution**: Check model path in config.py

**Issue**: Database locked error
- **Solution**: Close other database connections, restart backend

**Issue**: Invalid token
- **Solution**: Re-login and get a fresh token

---

## Support

For issues or questions:
- Check the main README.md
- Review error messages carefully
- Check API documentation at `/docs`
- Contact support team

---

**API Version**: 1.0.0
**Last Updated**: January 2026
