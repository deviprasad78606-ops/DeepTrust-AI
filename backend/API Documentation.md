# DeepTrust AI Backend API Documentation

This document describes all backend APIs developed for the DeepTrust AI project.

## 1. Home API

### Purpose
Check whether the backend server is running.

### Method
GET

### Endpoint
/

### Example Request

GET http://127.0.0.1:5000/

### Success Response

{
    "success": true,
    "message": "DeepTrust AI Backend Running"
}


## 2. Health API

### Purpose
Check backend health status.

### Method
GET

### Endpoint
/health

### Example Request

GET http://127.0.0.1:5000/health

### Success Response

{
    "status": "UP",
    "backend": "Running"
}

## 3. Upload API

### Purpose
Upload an image or video for deepfake analysis.

### Method
POST

### Endpoint
/upload

### Content-Type
multipart/form-data

### Parameter

Name : file

Type : File

Required : Yes

### Example Request

POST http://127.0.0.1:5000/upload

Body → Multipart Form

file → image.jpg

### Success Response

{
    "success": true,
    "filename": "abc123.jpg",
    "filepath": "uploads/abc123.jpg",
    "message": "Upload successful"
}


### Error Response

No file uploaded

{
    "success": false,
    "message": "No file uploaded"
}

No file selected

{
    "success": false,
    "message": "No file selected"
}

Invalid file type

{
    "success": false,
    "message": "Only JPG, JPEG, PNG and MP4 files are allowed"
}

## 4. Result API

### Purpose
Return prediction details for an uploaded file.

### Method
GET

### Endpoint
/result/<filename>

### Example Request

GET http://127.0.0.1:5000/result/test.jpg

### Success Response

{
    "success": true,
    "filename": "test.jpg",
    "prediction": "Pending",
    "authenticity_score": 0,
    "risk_level": "Unknown",
    "message": "AI model not connected yet"
}


## API Summary

| Method | Endpoint | Purpose |
|---------|----------|---------|
| GET | / | Backend status |
| GET | /health | Backend health |
| POST | /upload | Upload image/video |
| GET | /result/<filename> | Get analysis result |

