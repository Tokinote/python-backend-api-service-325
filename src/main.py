"""
Main application module for the Python Backend API Service.

This module initializes the FastAPI application, configures CORS,
sets up the API router, and defines custom exception handlers.
"""
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from src.api.v1.router import api_router
from src.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    description="""
    ## Python Backend API Service-325
    
    This API provides comprehensive endpoints for managing users, items, roles,
    permissions, and system features like audit logs and notifications.
    
    ### Features
    * **Users & Auth**: Secure JWT-based authentication.
    * **RBAC**: Role and permission management.
    * **Entities**: Items, categories, tags, and comments.
    * **Operations**: Audit logs, background tasks, and mailing.
    """,
    version="1.0.0",
    contact={
        "name": "API Support",
        "email": "support@example.com",
    },
    license_info={
        "name": "MIT",
    }
)

# Set all CORS enabled origins
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

app.include_router(api_router, prefix=settings.API_V1_STR)


@app.get("/", tags=["healthcheck"])
def health_check():
    """
    Check if the API is running successfully.
    
    Returns:
        dict: A dictionary containing the status and a welcome message.
    """
    return {"status": "ok", "message": "Service is running"}
