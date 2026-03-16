# Development Guide

## Project Structure
The project follows a standard layered architecture to ensure separation of concerns:
- `src/api`: FastAPI routers, endpoints, and dependency injections.
- `src/crud`: Reusable CRUD operations abstracting SQLAlchemy interactions.
- `src/models`: SQLAlchemy ORM models representing database tables.
- `src/schemas`: Pydantic models for request/response validation and serialization.
- `src/core`: Application configuration, security settings, and global definitions.
- `src/db`: Database session management and SQLAlchemy declarative base classes.

## Adding a New Feature
To add a new resource to the API, follow these steps:
1. **Create the Model:** Define the SQLAlchemy model in `src/models`. Remember to expose it in `src/db/base.py` for Alembic to detect it.
2. **Create Schemas:** Define Pydantic models in `src/schemas` for Create, Update, and standard Response structures.
3. **Create CRUD:** Extend the `CRUDBase` class in `src/crud/crud_yourmodel.py`.
4. **Create API Router:** Add your RESTful endpoints in `src/api/v1/endpoints/yourmodel.py`.
5. **Register Router:** Include the newly created router in `src/api/v1/router.py`.

## Pre-commit Hooks
We use pre-commit to enforce code style and catch issues early.
- Install the hooks: `pre-commit install`
- Run manually on all files: `pre-commit run --all-files`

## Running Tests
We use `pytest` for unit and integration testing. To run the test suite:
```bash
pytest tests/
```
Make sure your test database configuration is correctly set in your environment variables or `.env` file before running tests.