from fastapi import APIRouter
from src.api.v1.endpoints import users

api_router = APIRouter()

# Include specific domain routers here
api_router.include_router(users.router, prefix="/users", tags=["users"])
