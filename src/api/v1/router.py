from fastapi import APIRouter

from src.api.v1.endpoints import auth, items, system, users, utils

api_router = APIRouter()

# Grouping and properly tagging routers for improved OpenAPI documentation
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(items.router, prefix="/items", tags=["items"])
api_router.include_router(system.router, prefix="/system", tags=["system"])
api_router.include_router(utils.router, prefix="/utils", tags=["utils"])
