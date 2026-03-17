from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
import uuid

from db.session import get_db
from db.models import User, PasswordResetToken

router = APIRouter()

# Password reset request schema
class PasswordResetRequest(BaseModel):
    email: EmailStr

# Password reset schema
class PasswordReset(BaseModel):
    token: str
    new_password: str

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post("/forgot-password")
async def forgot_password(request: PasswordResetRequest, db: Session = Depends(get_db)):
    email = request.email
    user = db.query(User).filter(User.email == email).first()
    if not user:
        return {"message": "If email exists, reset link has been sent"}  # Obfuscate existence
    
    # Generate reset token
    reset_token = str(uuid.uuid4())
    token_expiry = datetime.utcnow() + timedelta(hours=1)
    
    # Store token
    token_record = PasswordResetToken(
        token=reset_token,
        user_id=user.id,
        expires_at=token_expiry
    )
    db.add(token_record)
    db.commit()
    
    # In production, send email with token via SQS/SNS
    print(f"RESET TOKEN for {email}: {reset_token}")
    
    return {"message": "If email exists, reset link has been sent"}

@router.post("/reset-password")
async def reset_password(request: PasswordReset, db: Session = Depends(get_db)):
    token_record = db.query(PasswordResetToken).filter(
        PasswordResetToken.token == request.token,
        PasswordResetToken.used == False,
        PasswordResetToken.expires_at > datetime.utcnow()
    ).first()
    
    if not token_record:
        raise HTTPException(status_code=400, detail="Invalid or expired token")
    
    user = db.query(User).filter(User.id == token_record.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Update password
    user.hashed_password = pwd_context.hash(request.new_password)
    token_record.used = True
    db.commit()
    
    return {"message": "Password reset successful"}

@router.post("/logout")
async def logout():
    return {"message": "Logged out successfully"}
