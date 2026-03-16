# Python Backend API Service 325

A high-performance Python backend API service built with FastAPI, SQLAlchemy, and PostgreSQL.

## Features
- **Authentication & Authorization:** JWT-based auth, Role-Based Access Control (RBAC) with Roles and Permissions.
- **User Management:** Create, read, update, and delete users.
- **Content Management:** Manage Items, Categories, and Tags.
- **Social Features:** Item comments and nested discussions.
- **System & Admin:** Audit logging, Notifications, and System health checks.
- **Email Integration:** Background tasks for sending utility emails.

## Quick Start

### Prerequisites
- Python 3.9+
- PostgreSQL

### Installation
1. Clone the repository.
2. Create a virtual environment and activate it.
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and configure your database settings.
5. Run database migrations (Alembic).
6. Start the development server: `uvicorn src.main:app --reload`

## Documentation
- Automatic interactive API documentation is available at `/docs` (Swagger UI).
- Alternative API documentation is available at `/redoc` (ReDoc).
- See [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) for detailed development guidelines.
- See [CONTRIBUTING.md](CONTRIBUTING.md) for rules on contributing to this project.