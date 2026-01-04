from fastapi import APIRouter

from src.api.v1.endpoints import (
    audit_logs,
    auth,
    items,
    notifications,
    permissions,
    roles,
    system,
    tags,
    users,
    utils,
)

api_router = APIRouter()
api_router.include_router(auth.router, tags=["login"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(items.router, prefix="/items", tags=["items"])
api_router.include_router(system.router, prefix="/system", tags=["system"])
api_router.include_router(utils.router, prefix="/utils", tags=["utils"])
api_router.include_router(audit_logs.router, prefix="/audit-logs", tags=["audit_logs"])
api_router.include_router(notifications.router, prefix="/notifications", tags=["notifications"])
api_router.include_router(roles.router, prefix="/roles", tags=["roles"])
api_router.include_router(permissions.router, prefix="/permissions", tags=["permissions"])
api_router.include_router(tags.router, prefix="/tags", tags=["tags"])
