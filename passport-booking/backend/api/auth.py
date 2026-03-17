from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
import bcrypt

from backend.db.session import get_db
from backend.db.models import User
from sqlalchemy import select
from backend.core.security import create_access_token
from datetime import timedelta

router = APIRouter()

class RegisterRequest(BaseModel):
    username: str
    email: str
    password: str

class LoginRequest(BaseModel):
    identifier: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    id: int
    username: str

@router.post("/api/register", response_model=UserResponse)
async def register_user(request: RegisterRequest, db: AsyncSession = Depends(get_db)):
    """Register new user with bcrypt hashed password"""
    
    # Check if user already exists
    query = select(User).where(
        (User.username == request.username) | (User.email == request.email)
    )
    result = await db.execute(query)
    existing_user = result.scalar_one_or_none()
    
    if existing_user:
        if existing_user.username == request.username:
            raise HTTPException(status_code=400, detail="Username already taken")
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Hash password with bcrypt
    hashed_password = bcrypt.hashpw(request.password.encode('utf-8'), bcrypt.gensalt())
    
    # Create new user
    user = User(
        username=request.username,
        email=request.email,
        hashed_password=hashed_password.decode('utf-8')
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    
    return UserResponse(id=user.id, username=user.username, email=user.email)

@router.post("/api/login", response_model=LoginResponse)
async def login_user(request: LoginRequest, db: AsyncSession = Depends(get_db)):
    """Login with bcrypt password verification"""
    
    # Find user by email or username
    query = select(User).where(
        (User.username == request.identifier) | (User.email == request.identifier)
    )
    result = await db.execute(query)
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    # Verify password with bcrypt
    if not bcrypt.checkpw(request.password.encode('utf-8'), user.hashed_password.encode('utf-8')):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    # Create access token
    access_token = create_access_token(
        data={"sub": str(user.id)},
        expires_delta=timedelta(hours=24)
    )
    
    return LoginResponse(
        access_token=access_token,
        token_type="bearer",
        id=user.id,
        username=user.username
    )
