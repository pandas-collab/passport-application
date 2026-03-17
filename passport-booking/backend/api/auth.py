from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.exc import IntegrityError
from passlib.hash import bcrypt
from pydantic import BaseModel, EmailStr

from backend.db.models import User
from backend.db.session import get_db

router = APIRouter()

class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str

@router.post("/api/register", response_model=UserResponse, status_code=201)
async def register(req: RegisterRequest, db: AsyncSession = Depends(get_db)):
    if len(req.username.strip()) == 0 or len(req.email.strip()) == 0:
        raise HTTPException(400, "username or email empty")
    if len(req.password) < 8:
        raise HTTPException(400, "password too short")
    pw_hash = bcrypt.hash(req.password)
    new_user = User(username=req.username, email=req.email, password_hash=pw_hash)
    db.add(new_user)
    try:
        await db.commit()
        await db.refresh(new_user)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(400, "username or email already exists")
    return UserResponse(id=new_user.id, username=new_user.username, email=new_user.email)
