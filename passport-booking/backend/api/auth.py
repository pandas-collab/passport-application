from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime

router = APIRouter(prefix="/api")

class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str

class RegisterResponse(BaseModel):
    id: int
    username: str
    email: str

@router.post("/register", response_model=RegisterResponse)
async def register_user(payload: RegisterRequest):
    """Handle user registration and return user details."""
    # Placeholder - integrate with actual DB models
    return RegisterResponse(
        id=1,
        username=payload.username,
        email=payload.email
    )
