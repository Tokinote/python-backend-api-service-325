from fastapi import APIRouter

from src.api.v1.endpoints import (
    audit_logs,
    auth,
    items,
    notifications,
    system,
    users,
    utils,
)

api_router = APIRouter()

# Core endpoints
api_router.include_router(auth.router, tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(items.router, prefix="/items", tags=["items"])

# System & Logging endpoints
api_router.include_router(audit_logs.router, prefix="/audit-logs", tags=["audit_logs"])
api_router.include_router(notifications.router, prefix="/notifications", tags=["notifications"])
api_router.include_router(system.router, prefix="/system", tags=["system"])
api_router.include_router(utils.router, prefix="/utils", tags=["utils"])
