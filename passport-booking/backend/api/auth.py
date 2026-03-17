from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import EmailStr, BaseModel, Field
from backend.db.models import User
from backend.core.security import hash_password, verify_password, create_access_token
from backend.core.middleware import get_db

router = APIRouter()

class RegisterRequest(BaseModel):
    username: str = Field(regex=r'^[A-Za-z0-9_\-]{4,32}$')
    email: EmailStr
    password: str = Field(min_length=8, max_length=256)

class RegisterResponse(BaseModel):
    id: int
    username: str
    email: str

class LoginRequest(BaseModel):
    identifier: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    id: int
    username: str

@router.post("/api/register", response_model=RegisterResponse, status_code=201)
async def register(req: RegisterRequest, db: AsyncSession = Depends(get_db)):
    # Check for existing username or email
    res1 = await db.execute(select(User).where(User.username == req.username))
    if res1.first():
        raise HTTPException(status_code=400, detail="Username already taken")
    res2 = await db.execute(select(User).where(User.email == req.email))
    if res2.first():
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        username=req.username,
        email=req.email,
        password_hash=hash_password(req.password)
    )
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return RegisterResponse(
        id=new_user.id,
        username=new_user.username,
        email=new_user.email
    )

@router.post("/api/login", response_model=LoginResponse)
async def login(req: LoginRequest, db: AsyncSession = Depends(get_db)):
    # identifier can be email or username
    stmt = select(User).where(
        (User.username == req.identifier) | (User.email == req.identifier)
    )
    res = await db.execute(stmt)
    user = res.scalar_one_or_none()

    if not user or not verify_password(req.password, user.password_hash):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token = create_access_token(user.id)
    return LoginResponse(
        access_token=token,
        token_type="bearer",
        id=user.id,
        username=user.username
    )
