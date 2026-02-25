from fastapi import APIRouter

from src.api.v1.endpoints import (
    auth,
    users,
    items,
    system,
    utils,
    audit_logs,
    notifications,
    roles,
    permissions,
    tags,
    categories,
    comments,
)

api_router = APIRouter()

# Core endpoints
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(items.router, prefix="/items", tags=["items"])

# Feature endpoints
api_router.include_router(categories.router, prefix="/categories", tags=["categories"])
api_router.include_router(tags.router, prefix="/tags", tags=["tags"])
api_router.include_router(comments.router, prefix="/comments", tags=["comments"])

# Administration and Auditing
api_router.include_router(audit_logs.router, prefix="/audit-logs", tags=["audit_logs"])
api_router.include_router(notifications.router, prefix="/notifications", tags=["notifications"])

# RBAC (Role-Based Access Control) endpoints
api_router.include_router(roles.router, prefix="/roles", tags=["roles"])
api_router.include_router(permissions.router, prefix="/permissions", tags=["permissions"])

# System and Utilities
api_router.include_router(system.router, prefix="/system", tags=["system"])
api_router.include_router(utils.router, prefix="/utils", tags=["utils"])