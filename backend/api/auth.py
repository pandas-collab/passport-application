from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel, EmailStr
from ..core.user_service import UserService
from ..db.session import get_db

router = APIRouter(prefix="/api", tags=["auth"])

class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str

class LoginRequest(BaseModel):
    identifier: str
    password: str

class ResetPasswordRequest(BaseModel):
    email: EmailStr
    new_password: str

@router.post("/register")
async def register(request: RegisterRequest, db: AsyncSession = Depends(get_db)):
    user = await UserService.register(db, request.username, request.email, request.password)
    if not user:
        raise HTTPException(status_code=400, detail="Username or email already registered")
    return {"id": user.id, "username": user.username, "email": user.email}

@router.post("/login")
async def login(request: LoginRequest, db: AsyncSession = Depends(get_db)):
    result = await UserService.login(db, request.identifier, request.password)
    if not result:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    return result

@router.post("/reset-password")
async def reset_password(request: ResetPasswordRequest, db: AsyncSession = Depends(get_db)):
    success = await UserService.reset_password(db, request.email, request.new_password)
    if not success:
        raise HTTPException(status_code=400, detail="User not found")
    return {"message": "Password reset successful"}
