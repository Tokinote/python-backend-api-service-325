# Python Backend API Service-325

A high-performance Python backend API service built with FastAPI, SQLAlchemy, and Pydantic. This service provides a robust foundation for building scalable web applications with comprehensive role-based access control and system monitoring.

## Features

- **Authentication & Authorization**: JWT-based authentication, Role-Based Access Control (RBAC) with granular permissions.
- **Core Entities**: Full CRUD operations for Users, Items, Categories, Tags, and Comments.
- **System Operations**: Automated Audit Logging, Email Notifications, and System Health Checks.
- **Security**: Password hashing with bcrypt, secure token handling, and CORS middleware.
- **Database**: SQLAlchemy ORM with PostgreSQL support and Alembic migrations.

## Getting Started

### Prerequisites
- Python 3.9+
- PostgreSQL

### Installation

1. Clone the repository
2. Create a virtual environment: `python -m venv venv`
3. Activate the environment: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and configure your database and SMTP settings.

### Running the Application

```bash
uvicorn src.main:app --reload
```

The API will be available at `http://localhost:8000`.

## Documentation

- [Development Guide](docs/DEVELOPMENT.md)
- [API Reference](docs/API_REFERENCE.md)
- [Contributing Guidelines](CONTRIBUTING.md)

## License

MIT License