# Python Backend API Service-325

A high-performance Python backend API service project providing core functionality and robust documentation.

## Features

- **Authentication & Authorization**: Secure JWT-based auth with access tokens.
- **RBAC**: Advanced Role-Based Access Control utilizing `roles` and `permissions`.
- **Audit Logging**: Comprehensive system tracking for user actions and data mutations.
- **Content Management**: Scalable models for `items`, `categories`, `tags`, and user `comments`.
- **System Operations**: Push notifications and system utility endpoints.

## Getting Started

### Prerequisites
- Python 3.9+
- PostgreSQL

### Installation & Setup

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure the environment:
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```
5. Start the development server:
   ```bash
   uvicorn src.main:app --reload
   ```

### API Documentation

Once the server is running, the interactive API documentation is automatically generated and available at:
- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## Development Guidelines

This project uses `pre-commit` hooks for code formatting and linting. Ensure you install the hooks before committing code:
```bash
pre-commit install
```
