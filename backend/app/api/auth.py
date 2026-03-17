import os
import bcrypt
import jwt
from datetime import datetime, timedelta, timezone
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.db.session import get_db
from backend.db.models import User

router = APIRouter(prefix="/api", tags=["auth"])


class LoginRequest(BaseModel):
    email: str
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    id: int
    username: str


@router.post("/login", response_model=LoginResponse)
async def login(
    request: LoginRequest,
    db: AsyncSession = Depends(get_db)
):
    """Authenticate user and return JWT token."""
    
    # Query user by email
    stmt = select(User).where(User.email == request.email)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    # Verify password
    if not bcrypt.checkpw(
        request.password.encode("utf-8"),
        user.password_hash.encode("utf-8")
    ):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    # Generate JWT token
    secret = os.getenv("PASSPORT_JWT_SECRET", "dev-secret-change-in-prod")
    exp = datetime.now(tz=timezone.utc) + timedelta(hours=1)
    payload = {
        "sub": user.id,
        "exp": int(exp.timestamp())
    }
    
    token = jwt.encode(payload, secret, algorithm="HS256")
    
    return {
        "access_token": token,
        "token_type": "bearer",
        "id": user.id,
        "username": user.username
    }
