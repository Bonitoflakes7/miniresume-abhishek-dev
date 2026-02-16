# Mini Resume Collector API

## Python Version
Python 3.10.9

## Installation
pip install -r requirements.txt

## Run the application
fastapi dev main.py

## API Endpoints

### Health Check
GET /health

Response:
{
  "status": "ok"
}

### Submit Resume
POST /resumes

Request Body:
{
  "name": "Abhi Dev",
  "email": "abhi@example.com",
  "phone": "9876543210",
  "skills": ["Python", "FastAPI"],
  "experience_years": 1
}

Response:
{
  "msg": "Resume Submited Successfully",
  "resume_id": 1
}
