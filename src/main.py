from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from src.api.v1.router import api_router
from src.core.config import settings

tags_metadata = [
    {
        "name": "auth",
        "description": "Authentication operations. Login and token generation.",
    },
    {
        "name": "users",
        "description": "User management and operations. Includes profile updates and user listings.",
    },
    {
        "name": "roles",
        "description": "Role-Based Access Control (RBAC) role management.",
    },
    {
        "name": "audit_logs",
        "description": "System audit and activity logging. Read-only records of actions.",
    },
    {
        "name": "items",
        "description": "Core item management with category and tag associations.",
    }
]

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="High-performance Python backend API service with RBAC, Audit Logging, and Content Management features.",
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    openapi_tags=tags_metadata,
    contact={
        "name": "API Support",
        "email": "support@example.com",
    },
    license_info={
        "name": "MIT",
    }
)

if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

app.include_router(api_router, prefix=settings.API_V1_STR)
