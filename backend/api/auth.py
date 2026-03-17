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

from sqlalchemy.future import select
from datetime import datetime, timedelta
import uuid
import hashlib
from fastapi import HTTPException, BackgroundTasks, Depends, Body, pathways
from backend.schemas import auth_schema

@router.post("/forgot-password")
async def forgot_password(
    request: auth_schema.ForgotPasswordRequest,
    db: AsyncSession = Depends(get_db),
    background_tasks: BackgroundTasks = BackgroundTasks()
):
    result = await db.execute(select(User).where(User.email == request.email))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    token = hashlib.sha256(str(uuid.uuid4()).encode()).hexdigest()
    reset_token = PasswordResetToken(
        user_id=user.id,
        token=token,
        expires_at=datetime.utcnow() + timedelta(hours=24)
    )
    db.add(reset_token)
    await db.commit()
    
    background_tasks.add_task(send_reset_email, user.email, token)
    return {"message": "Password reset email sent"}

@router.post("/reset-password")
async def reset_password(
    request: auth_schema.PasswordResetRequest,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(PasswordResetToken).where(
        PasswordResetToken.token == request.token,
        PasswordResetToken.used.is_(False),
        PasswordResetToken.expires_at > datetime.utcnow()
    ))
    
    token_entry = result.scalar_one_or_none()
    if not token_entry:
        raise HTTPException(status_code=400, detail="Invalid or expired token")
    
    user = token_entry.user
    user.hashed_password = get_password_hash(request.new_password)
    token_entry.used = True
    
    await db.commit()
    return {"message": "Password updated successfully"}
    
async def send_reset_email(email: str, token: str):
    print(f"TODO: Implement email sending for {email} with token {token}")
    pass
