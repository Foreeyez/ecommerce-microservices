# Auth Service (Django + DRF + JWT)

This is a microservice for user authentication, built with **Django REST Framework** and **PostgreSQL**.  
It provides endpoints for **register**, **login**, and **profile** using JWT authentication.

---

## Features
- User registration
- Login with JWT (access + refresh tokens)
- Protected profile endpoint
- Automated tests with pytest
- Interactive API docs (Swagger + ReDoc)

---

## Tech Stack
- Python 3.x
- Django 5.x
- Django REST Framework
- PostgreSQL
- drf-spectacular (Swagger / ReDoc docs)
- pytest (testing)

---

## Setup Instructions

### 1. Clone repo
```bash
git clone <your-repo-url>
cd auth_service
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate    # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup PostgreSQL
- Create a database in PostgreSQL (e.g., `auth_db`).
- Update `auth_service/settings.py` with your DB credentials.

Example:
```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "auth_db",
        "USER": "postgres",
        "PASSWORD": "yourpassword",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
```

### 5. Run migrations
```bash
python manage.py migrate
```

### 6. Start server
```bash
python manage.py runserver
```

Server runs at: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## API Docs
- Swagger UI → [http://127.0.0.1:8000/api/docs/](http://127.0.0.1:8000/api/docs/)
- ReDoc → [http://127.0.0.1:8000/api/redoc/](http://127.0.0.1:8000/api/redoc/)

---

## Running Tests
Run all tests with:
```bash
pytest -v
```

---

## Project Structure
```
auth_service/
│
├── auth_service/        # main project (settings, urls, wsgi)
├── users/               # user app (models, views, serializers, urls)
├── tests/               # test cases (pytest)
│   └── test_auth.py
│
├── manage.py
├── pytest.ini
├── requirements.txt
└── README(auth_service).md
```

---

## Endpoints Overview

| Method | Endpoint         | Description            | Auth Required |
|--------|------------------|------------------------|---------------|
| POST   | /auth/register/  | Register new user      | ❌            |
| POST   | /auth/login/     | Login, get JWT tokens  | ❌            |
| GET    | /auth/profile/   | Get logged-in profile  | ✅            |

---

## Authentication
- Uses **JWT** via `djangorestframework-simplejwt`
- After login, copy `access` token and include in headers:

```http
Authorization: Bearer <your_token>
```

---

## Next Steps
- Containerize with Docker
- Add CI/CD pipeline
- Deploy to AWS

