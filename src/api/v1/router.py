from fastapi import APIRouter

from src.api.v1.endpoints import auth, items, system, users, utils, audit_logs

api_router = APIRouter()
api_router.include_router(auth.router, tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(items.router, prefix="/items", tags=["items"])
api_router.include_router(system.router, prefix="/system", tags=["system"])
api_router.include_router(utils.router, prefix="/utils", tags=["utils"])
api_router.include_router(audit_logs.router, prefix="/audit-logs", tags=["audit logs"])
