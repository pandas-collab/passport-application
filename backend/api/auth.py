from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from backend.db.session import AsyncSessionLocal
from backend.db.models import User
from backend.core.security import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/api", tags=["auth"])

class RegisterRequest(BaseModel):
    username: str
    email: str
    password: str

class LoginRequest(BaseModel):
    identifier: str
    password: str

def get_session():
    return AsyncSessionLocal()

@router.post("/register")
async def register(req: RegisterRequest, db: AsyncSession = Depends(get_session)):
    from sqlalchemy import select
    res = await db.execute(select(User).where((User.username == req.username) | (User.email == req.email)))
    if res.scalar():
        raise HTTPException(status_code=400, detail="User already exists")
    u = User(username=req.username, email=req.email, hashed_password=hash_password(req.password))
    db.add(u)
    await db.commit()
    await db.refresh(u)
    return {"id": u.id, "username": u.username, "email": u.email}

@router.post("/login")
async def login(req: LoginRequest, db: AsyncSession = Depends(get_session)):
    from sqlalchemy import select
    res = await db.execute(select(User).where((User.username == req.identifier) | (User.email == req.identifier)))
    user = res.scalar()
    if not user or not verify_password(req.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    token = create_access_token({"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer", "id": user.id, "username": user.username}
