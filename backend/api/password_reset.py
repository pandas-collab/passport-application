""" password_reset.py - FastAPI endpoints for password-reset flow  """

import uuid
from datetime import datetime, timedelta
from typing import Annotated

import boto3
from botocore.exceptions import BotoCoreError, ClientError
from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy import Column, DateTime, ForeignKey, String, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import relationship

from backend.core.security import get_password_hash
from backend.db.session import AsyncSessionLocal
from backend.db.models import User

router = APIRouter(tags=["password-reset"])

# -----------------------------
# Internal token model / table
# -----------------------------
from backend.db.models import Base


class PasswordResetToken(Base):
    __tablename__ = "password_reset_tokens"

    token = Column(String(64), primary_key=True)
    user_id = Column(
        "user_id",
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    expires_at = Column(DateTime, nullable=False)


# -----------------------------
# Schemas
# -----------------------------
class ResetRequest(BaseModel):
    email: EmailStr


class ResetConfirm(BaseModel):
    token: str
    new_password: str = Field(..., min_length=6)


# -----------------------------
# AsyncSession dependency
# -----------------------------
async def get_session() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        yield session


SessionDep = Annotated[AsyncSession, Depends(get_session)]


# -----------------------------
# GET /api/request-reset
# -----------------------------
@router.get("/request-reset")
async def request_reset_token(
    email: EmailStr = Query(...),
    session: SessionDep = Depends(),
):
    stmt = select(User).where(User.email == email)
    res = await session.execute(stmt)
    user = res.scalar_one_or_none()

    if user:
        token = uuid.uuid4().hex
        expires = datetime.utcnow() + timedelta(hours=24)

        session.add(PasswordResetToken(token=token, user_id=user.id, expires_at=expires))
        await session.commit()

        reset_link = (
            "http://localhost:8000/reset?token="
            + token
            if (import os; os.getenv("ASGI_ENV") == "development")
            else "https://passport.local/reset?token=" + token
        )

        try:
            client = boto3.client("ses", region_name="us-east-1")
            client.send_email(
                Source="noreply@passport-booking.com",
                Destination={"ToAddresses": [user.email]},
                Message={
                    "Subject": {"Data": "Reset your password"},
                    "Body": {
                        "Text": {
                            "Data": (
                                f"Click the link below to reset your password:\n{reset_link}\n"
                                f"This link expires in 24 hours."
                            )
                        }
                    },
                },
            )
        except (BotoCoreError, ClientError):
            # silently ignore (security practice)
            pass

    return {"detail": "If the email exists, a reset link has been sent."}


# -----------------------------
# POST /api/reset
# -----------------------------
@router.post("/reset")
async def reset_password(
    body: ResetConfirm,
    session: SessionDep = Depends(),
):
    stmt = (
        select(PasswordResetToken)
        .where(
            PasswordResetToken.token == body.token,
            PasswordResetToken.expires_at > datetime.utcnow(),
        )
    )
    res = await session.execute(stmt)
    token_row = res.scalar_one_or_none()

    if not token_row:
        raise HTTPException(status_code=400, detail="Invalid or expired token")

    # get user
    user_stmt = select(User).where(User.id == token_row.user_id)
    user = (await session.execute(user_stmt)).scalar_one()

    user.password_hash = get_password_hash(body.new_password)

    # single-use token: delete
    await session.execute(delete(PasswordResetToken).where(PasswordResetToken.token == body.token))
    await session.commit()

    return {"detail": "Password updated successfully."}
