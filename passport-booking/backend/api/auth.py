from fastapi import APIRouter, HTTPException, Depends
from pydantic import EmailStr
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from passlib.context import CryptContext
from datetime import datetime, timedelta

from backend.db.models import User
from backend.core.security import create_access_token, verify_password
from backend.db.session import get_db

router = APIRouter(prefix="/api")

class LoginRequest:
    def __init__(self, email: EmailStr, password: str):
        self.email = email
        self.password = password

from pydantic import BaseModel

class LoginPayload(BaseModel):
    email: EmailStr
    password: str

@router.post("/sessions")
async def create_session(payload: LoginPayload, db: AsyncSession = Depends(get_db)):
    """Create a new session (login)."""
    # Query user by email
    stmt = select(User).where(User.email == payload.email)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()
    
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=400, detail="Invalid email or password")
    
    # Create access token
    access_token = create_access_token(data={"sub": str(user.id)})
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.id
    }
