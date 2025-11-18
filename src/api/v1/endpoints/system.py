from typing import Any
from fastapi import APIRouter

from src.schemas.msg import Msg

router = APIRouter()


@router.get("/health", response_model=Msg)
def health_check() -> Any:
    """
    System health check endpoint for load balancers and orchestrators.
    """
    return {"msg": "System is healthy"}


@router.get("/ping", response_model=Msg)
def ping() -> Any:
    """
    Simple ping endpoint to check API availability.
    """
    return {"msg": "pong"}
