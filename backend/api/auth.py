from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.security import hash_password, verify_password, create_token
from backend.db.models import User
from backend.db.session import async_session

router = APIRouter(prefix="/api", tags=["auth"])


class LoginRequest(BaseModel):
    identifier: str
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    id: int
    username: str


@router.post("/login", response_model=LoginResponse)
async def login(payload: LoginRequest, session: AsyncSession = Depends(lambda: async_session)):
    stmt = select(User).where(
        (User.email == payload.identifier) | (User.username == payload.identifier)
    )
    res = await session.execute(stmt)
    user = res.scalar_one_or_none()

    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token = create_token(user_id=user.id)
    return LoginResponse(
        access_token=token,
        token_type="bearer",
        id=user.id,
        username=user.username,
    )
