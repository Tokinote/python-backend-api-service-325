# Python Backend API Service-325

A high-performance Python backend API service providing a robust foundation for building scalable web applications.

## Features

- **Authentication & Authorization**: Secure JWT-based authentication, complete with Role-Based Access Control (RBAC) and granular Permissions.
- **Core Entities**: Full CRUD operations for Users, Items, Categories, Tags, and Comments.
- **System & Monitoring**: Audit Logging for tracking changes, Notifications system, and System health check endpoints.
- **Utilities**: Integrated email sending utilities.
- **Developer Experience**: Configured with pre-commit hooks, PEP8 compliance, and structured for maintainability.

## Prerequisites

- Python 3.9+
- PostgreSQL or compatible SQL database
- Redis (optional, for caching/celery)

## Setup and Installation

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

4. **Configuration**
   ```bash
   cp .env.example .env
   ```
   Update the `.env` file with your database credentials and secret keys.

5. **Run the application**
   ```bash
   uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
   ```

## API Documentation

Once the server is running, interactive API documentation is automatically generated and available at:
- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## Contributing

Please see [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines on how to contribute to this project.
