from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from passlib.context import CryptContext
from backend.db.models import User
from backend.core.session import get_session
from .schemas import RegisterRequest, LoginRequest
from backend.core.security import create_access_token, verify_password
import re

router = APIRouter(prefix="/api", tags=["auth"])
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def validate_register_payload(username: str, email: str, password: str):
    if not re.fullmatch(r"[a-zA-Z0-9\-_]{4,32}", username):
        raise HTTPException(status_code=400, detail="invalid username")
    if len(password) < 6:
        raise HTTPException(status_code=400, detail="password too short")


@router.post("/register")
async def register_user(
    payload: RegisterRequest, session: AsyncSession = Depends(get_session)
):
    validate_register_payload(payload.username, payload.email, payload.password)

    # Check uniqueness
    res = await session.execute(
        User.__table__.select().where(
            (User.username == payload.username) | (User.email == payload.email)
        )
    )
    if res.first():
        raise HTTPException(status_code=400, detail="username/email taken")

    user = User(
        username=payload.username,
        email=payload.email,
        password_hash=pwd_context.hash(payload.password),
    )
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return {"id": user.id, "username": user.username, "email": user.email}


@router.post("/login")
async def login_user(
    payload: LoginRequest, session: AsyncSession = Depends(get_session)
):
    res = await session.execute(
        User.__table__.select().where(
            (User.username == payload.identifier) | (User.email == payload.identifier)
        )
    )
    user = res.first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=400, detail="invalid credentials")

    token = create_access_token(data={"sub": str(user.id)})

    return {
        "access_token": token,
        "token_type": "bearer",
        "id": user.id,
        "username": user.username,
    }
