# API Reference

This project leverages FastAPI's automatic OpenAPI schema generation to provide interactive API documentation.

## Interactive Documentation

Once the application is running locally, you can access the interactive API documentation at:

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs) (Best for testing endpoints directly in the browser)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc) (Best for reading comprehensive endpoint definitions)

## Authentication Flow

Most API endpoints require a valid JWT token. To authenticate:

1. Send a `POST` request to `/api/v1/login/access-token` with standard OAuth2 form data (`username` and `password`).
2. The server will respond with an `access_token`.
3. Include this token in the headers of subsequent requests:
   ```http
   Authorization: Bearer <your_access_token>
   ```

## Core API Versions

All endpoints are prefixed with the API version, currently `/api/v1/`.

### Major Endpoint Groups

- `/api/v1/auth`: Authentication and password recovery
- `/api/v1/users`: User management and profile operations
- `/api/v1/roles` & `/api/v1/permissions`: RBAC management
- `/api/v1/items`: Item CRUD operations
- `/api/v1/categories` & `/api/v1/tags`: Taxonomy and classification
- `/api/v1/comments`: Interactive discussions on items
- `/api/v1/audit_logs`: Read-only endpoints for system administrators to track actions
- `/api/v1/notifications`: User notification delivery and status tracking

## Error Handling

The API uses standard HTTP status codes:
- `200/201`: Success
- `400`: Bad Request (Validation errors or business logic violations)
- `401`: Unauthorized (Invalid or missing token)
- `403`: Forbidden (Insufficient permissions)
- `404`: Not Found
- `500`: Internal Server Error