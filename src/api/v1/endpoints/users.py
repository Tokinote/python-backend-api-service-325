from typing import List
from fastapi import APIRouter, HTTPException, status
from src.schemas.user import UserCreate, UserResponse

router = APIRouter()

# Mock database for initial development phase
_mock_users_db = []

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user_in: UserCreate):
    """Create a new user."""
    if any(u.get("email") == user_in.email for u in _mock_users_db):
        raise HTTPException(status_code=400, detail="Email already registered")
    
    new_user = {
        "id": len(_mock_users_db) + 1,
        "email": user_in.email,
        "username": user_in.username,
        "is_active": user_in.is_active
    }
    _mock_users_db.append(new_user)
    return new_user

@router.get("/", response_model=List[UserResponse])
def read_users():
    """Retrieve all users."""
    return _mock_users_db
