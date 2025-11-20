from typing import Any
from fastapi import APIRouter, Depends
from pydantic import EmailStr

from src.api import dependencies
from src.models.user import User
from src.schemas.msg import Msg
from src.utils.email import send_test_email

router = APIRouter()

@router.post("/test-email", response_model=Msg, status_code=201)
def test_email(
    email_to: EmailStr,
    current_superuser: User = Depends(dependencies.get_current_active_superuser),
) -> Any:
    """
    Test emails.
    Requires superuser privileges.
    """
    send_test_email(email_to=email_to)
    return {"msg": "Test email sent"}
