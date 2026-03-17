from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel, EmailStr
from backend.db.models import User
from backend.db.session import get_db
from backend.core.security import get_password_hash, create_access_token
import boto3
from datetime import timedelta

router = APIRouter()

class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str

class RegisterResponse(BaseModel):
    id: int
    username: str
    email: str

@router.post("/register", response_model=RegisterResponse)
async def register(request: RegisterRequest, db: AsyncSession = Depends(get_db)):
    # Check if user exists
    from sqlalchemy import select
    existing_user = await db.execute(
        select(User).where(User.email == request.email)
    )
    if existing_user.scalar_one_or_none():
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    
    # Check username uniqueness
    existing_username = await db.execute(
        select(User).where(User.username == request.username)
    )
    if existing_username.scalar_one_or_none():
        raise HTTPException(
            status_code=400,
            detail="Username already taken"
        )
    
    # Create user
    hashed_password = get_password_hash(request.password)
    user = User(
        username=request.username,
        email=request.email,
        hashed_password=hashed_password,
        is_verified=False
    )
    
    db.add(user)
    await db.commit()
    await db.refresh(user)
    
    # Send verification email
    try:
        client = boto3.client('ses', region_name='us-east-1')
        client.send_email(
            Source='noreply@passport-booking.com',
            Destination={'ToAddresses': [request.email]},
            Message={
                'Subject': {'Data': 'Verify your passport booking account'},
                'Body': {
                    'Text': {
                        'Data': f'Your account has been created. Please verify your email to continue.'
                    }
                }
            }
        )
    except Exception as e:
        print(f"Error sending email: {e}")
    
    return RegisterResponse(
        id=user.id,
        username=user.username,
        email=user.email
    )
