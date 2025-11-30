from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from src.api.v1.router import api_router
from src.core.config import settings


def get_application() -> FastAPI:
    """
    Creates and configures the FastAPI application instance.
    Refactored to use an application factory pattern for better testability.
    """
    app = FastAPI(
        title=settings.PROJECT_NAME,
        openapi_url=f"{settings.API_V1_STR}/openapi.json",
        description="A high performance python backend API service.",
        version="1.0.0",
    )

    # Configure CORS
    if settings.BACKEND_CORS_ORIGINS:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )

    # Register core API router
    app.include_router(api_router, prefix=settings.API_V1_STR)

    return app


app = get_application()
