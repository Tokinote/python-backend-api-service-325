# Python Backend API Service-325

A high-performance Python backend API service project built with FastAPI, SQLAlchemy, and Pydantic.

## Features
- **User Management**: Authentication, authorization, and profile management.
- **Role-Based Access Control (RBAC)**: Fine-grained permissions and roles.
- **Content Management**: Create and manage items, categories, tags, and comments.
- **System Operations**: Audit logging, notifications, and email utilities.
- **API Documentation**: Auto-generated Swagger UI and ReDoc.

## Requirements
- Python 3.9+
- PostgreSQL 13+
- Redis (optional, for caching/celery)

## Setup Instructions

1. **Clone the repository**
```bash
git clone <repository-url>
cd python-backend-api-service-325
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
Copy `.env.example` to `.env` and update the database URL and secret keys.
```bash
cp .env.example .env
```

5. **Run database migrations**
```bash
alembic upgrade head
```

6. **Start the application**
```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

## API Documentation
Once the server is running, you can access the interactive API documentation at:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Testing
To run the test suite, use pytest:
```bash
pytest
```
