"""Authentication API endpoints."""

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from typing import Optional

from backend.app.services.user_service import UserService
from backend.app.database import get_db

router = APIRouter(prefix="/auth", tags=["authentication"])

class UserRegistrationRequest(BaseModel):
    email: EmailStr
    username: str
    password: str

class UserLoginRequest(BaseModel):
    username_or_email: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    username: str

    class Config:
        from_attributes = True

@router.post("/register", response_model=UserResponse)
async def register_user(request: UserRegistrationRequest, db: Session = Depends(get_db)):
    """Register a new user with secure password storage."""
    user_service = UserService(db)
    
    try:
        user = user_service.register_user(
            email=request.email,
            username=request.username,
            password=request.password
        )
        return user
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login")
async def login_user(request: UserLoginRequest, db: Session = Depends(get_db)):
    """Authenticate user login."""
    user_service = UserService(db)
    
    user = user_service.authenticate_user(
        username_or_email=request.username_or_email,
        password=request.password
    )
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    # TODO: Implement JWT token generation
    return {
        "message": "Login successful",
        "user": {"id": user.id, "email": user.email, "username": user.username}
    }

@router.post("/change-password")
async def change_password(
    user_id: int,
    old_password: str,
    new_password: str,
    db: Session = Depends(get_db)
):
    """Change user password."""
    user_service = UserService(db)
    
    success = user_service.change_password(
        user_id=user_id,
        old_password=old_password,
        new_password=new_password
    )
    
    if not success:
        raise HTTPException(status_code=400, detail="Invalid password or user")
    
    return {"message": "Password changed successfully"}

@router.post("/forgot-password")
async def forgot_password(email: EmailStr, db: Session = Depends(get_db)):
    """Initiate password reset."""
    user_service = UserService(db)
    
    try:
        token = user_service.reset_password_token(email)
        return {
            "message": "Password reset email sent",
            "token": token  # In production, don't return token in response
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
