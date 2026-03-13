from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from src.api.v1.router import api_router
from src.core.config import settings

# OpenAPI Documentation Tags Metadata
tags_metadata = [
    {
        "name": "auth",
        "description": "Authentication and authorization operations (Login, Token generation).",
    },
    {
        "name": "users",
        "description": "User management and profile operations.",
    },
    {
        "name": "items",
        "description": "Manage items and assets across the platform.",
    },
    {
        "name": "roles",
        "description": "Role-Based Access Control (RBAC) configuration.",
    },
    {
        "name": "categories",
        "description": "Categorization endpoints for structuring items.",
    },
    {
        "name": "comments",
        "description": "User comments and interactions on platform items.",
    },
    {
        "name": "system",
        "description": "System health, status, and utility endpoints.",
    },
]

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="A high-performance Python backend API service providing robust core functionality.",
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    openapi_tags=tags_metadata,
    docs_url="/docs",
    redoc_url="/redoc",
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


@app.get("/", tags=["system"])
def root():
    """
    Root endpoint providing basic API metadata and navigation links.
    """
    return {
        "message": f"Welcome to {settings.PROJECT_NAME}",
        "docs_url": "/docs",
        "redoc_url": "/redoc"
    }
