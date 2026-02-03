# Healthcare Backend API - Django Assignment

**Submitted by:** Vishesh  
**Position:** Backend Developer Intern  
**Submission Date:** February 4, 2026

---

## Project Overview

A fully functional Healthcare Backend API built with Django, Django REST Framework, and PostgreSQL. The system provides secure user authentication using JWT tokens and enables management of patient and doctor records with a robust mapping system.

---

## Features Implemented

### 1. Authentication APIs

- User Registration with email verification
- User Login with JWT token generation
- Secure password validation

### 2. Patient Management APIs

- Create new patient records (authenticated users only)
- View all patients (filtered by creator)
- View specific patient details with assigned doctors
- Update patient information
- Delete patient records

### 3. Doctor Management APIs

- Create new doctor records (authenticated users only)
- View all doctors
- View specific doctor details with assigned patients
- Update doctor information
- Delete doctor records

### 4. Patient-Doctor Mapping APIs

- Assign doctors to patients
- View all patient-doctor mappings
- View all doctors assigned to a specific patient
- Remove doctor assignments

---

## Technology Stack

- **Framework:** Django 5.0.1
- **API Framework:** Django REST Framework 3.14.0
- **Authentication:** djangorestframework-simplejwt 5.3.1
- **Database:** PostgreSQL
- **Additional Libraries:**
  - psycopg2-binary 2.9.11 (PostgreSQL adapter)
  - python-decouple 3.8 (Environment variables)
  - django-cors-headers 4.3.1 (CORS support)

---

## Project Structure

```
healthcare_backend/
├── accounts/              # User authentication app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── patients/              # Patient management app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── doctors/               # Doctor management app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── healthcare_backend/    # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
└── .env                   # Environment variables
```

---

## Setup Instructions

### Prerequisites

- Python 3.8+
- PostgreSQL 12+
- pip (Python package manager)

### Installation Steps

1. **Clone/Extract the project**

   ```bash
   cd healthcare-backend
   ```

2. **Create Virtual Environment**

   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1  # For PowerShell
   # OR
   source .venv/bin/activate      # For Linux/Mac
   ```

3. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**

   Create a `.env` file in the project root:

   ```env
   SECRET_KEY=your-secret-key-here
   DEBUG=True

   DATABASE_NAME=healthcare_db
   DATABASE_USER=postgres
   DATABASE_PASSWORD=your-password
   DATABASE_HOST=localhost
   DATABASE_PORT=5432
   ```

5. **Create PostgreSQL Database**

   ```sql
   CREATE DATABASE healthcare_db;
   ```

6. **Run Migrations**

   ```bash
   python manage.py migrate
   ```

7. **Start Development Server**
   ```bash
   python manage.py runserver
   ```

The API will be available at: `http://127.0.0.1:8000/`

---

## API Endpoints

### Authentication

| Method | Endpoint              | Description              |
| ------ | --------------------- | ------------------------ |
| POST   | `/api/auth/register/` | Register new user        |
| POST   | `/api/auth/login/`    | Login and get JWT tokens |

### Patients

| Method | Endpoint              | Description         | Auth Required |
| ------ | --------------------- | ------------------- | ------------- |
| POST   | `/api/patients/`      | Create patient      | Yes           |
| GET    | `/api/patients/`      | List all patients   | Yes           |
| GET    | `/api/patients/<id>/` | Get patient details | Yes           |
| PUT    | `/api/patients/<id>/` | Update patient      | Yes           |
| DELETE | `/api/patients/<id>/` | Delete patient      | Yes           |

### Doctors

| Method | Endpoint             | Description        | Auth Required |
| ------ | -------------------- | ------------------ | ------------- |
| POST   | `/api/doctors/`      | Create doctor      | Yes           |
| GET    | `/api/doctors/`      | List all doctors   | Yes           |
| GET    | `/api/doctors/<id>/` | Get doctor details | Yes           |
| PUT    | `/api/doctors/<id>/` | Update doctor      | Yes           |
| DELETE | `/api/doctors/<id>/` | Delete doctor      | Yes           |

### Patient-Doctor Mappings

| Method | Endpoint                      | Description              | Auth Required |
| ------ | ----------------------------- | ------------------------ | ------------- |
| POST   | `/api/mappings/`              | Assign doctor to patient | Yes           |
| GET    | `/api/mappings/`              | List all mappings        | Yes           |
| GET    | `/api/mappings/patient/<id>/` | Get patient's doctors    | Yes           |
| DELETE | `/api/mappings/<id>/`         | Remove mapping           | Yes           |

---

## API Testing Examples

### 1. Register User

```json
POST /api/auth/register/
{
    "name": "Priya Sharma",
    "email": "priya.sharma@example.com",
    "password": "SecurePass123",
    "password2": "SecurePass123"
}
```

**Response:**

```json
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "name": "Priya Sharma",
    "email": "priya.sharma@example.com"
  },
  "tokens": {
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  }
}
```

### 2. Login

```json
POST /api/auth/login/
{
    "email": "priya.sharma@example.com",
    "password": "SecurePass123"
}
```

### 3. Create Patient (requires Authorization header)

```json
POST /api/patients/
Headers: Authorization: Bearer <access_token>

{
    "name": "Raj Kumar",
    "age": 35,
    "gender": "M",
    "contact": "9876543210",
    "address": "123 MG Road, Mumbai, Maharashtra",
    "medical_history": "Diabetes, Hypertension"
}
```

### 4. Create Doctor

```json
POST /api/doctors/
Headers: Authorization: Bearer <access_token>

{
    "name": "Dr. Arun Mehta",
    "specialization": "Cardiology",
    "contact": "9123456789",
    "email": "arun.mehta@hospital.com",
    "experience_years": 15,
    "qualification": "MBBS, MD (Cardiology), FACC"
}
```

### 5. Assign Doctor to Patient

```json
POST /api/mappings/
Headers: Authorization: Bearer <access_token>

{
    "patient": 1,
    "doctor": 1,
    "notes": "Assigned for regular diabetes and heart checkups"
}
```

---

## Security Features

- JWT-based authentication
- Password validation and hashing
- User-specific data access control
- CORS protection
- Environment variable management for sensitive data
- Token expiration (Access: 1 day, Refresh: 7 days)

---

## Database Models

### User (Django built-in)

- username (email)
- email
- first_name
- password

### Patient

- name
- age
- gender
- contact
- address
- medical_history
- created_by (FK to User)
- created_at
- updated_at

### Doctor

- name
- specialization
- contact
- email
- experience_years
- qualification
- created_by (FK to User)
- created_at
- updated_at

### PatientDoctorMapping

- patient (FK to Patient)
- doctor (FK to Doctor)
- assigned_date
- notes

---

## Testing Status

All APIs have been thoroughly tested using Postman:

- User Registration & Login
- Patient CRUD operations
- Doctor CRUD operations
- Patient-Doctor mapping operations
- Authentication & Authorization
- Data validation & error handling

---

## Assignment Requirements Met

- Django and Django REST Framework used
- PostgreSQL database integration
- JWT authentication implemented
- RESTful API endpoints created
- Django ORM for database modeling
- Error handling and validation
- Environment variables for configuration
- Secure authentication on protected endpoints
- Best practices followed

---

## Contact

For any queries regarding this submission, please feel free to reach out.

**Thank you for the opportunity!**
