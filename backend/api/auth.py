from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.db.models import User
from backend.db.session import get_db
from pydantic import BaseModel, EmailStr

router = APIRouter(prefix="/api")

class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str

class RegisterResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

class LoginRequest(BaseModel):
    identifier: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    id: int
    username: str

@router.post("/register", response_model=RegisterResponse)
def register_user(request: RegisterRequest, db: Session = Depends(get_db)):
    # Check if user exists
    if db.query(User).filter(User.email == request.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    
    if db.query(User).filter(User.username == request.username).first():
        raise HTTPException(status_code=400, detail="Username already taken")
    
    # Create user
    user = User(
        username=request.username,
        email=request.email,
        hashed_password=request.password  # In real app, hash the password
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return RegisterResponse(id=user.id, username=user.username, email=user.email)

@router.post("/login", response_model=LoginResponse)
def login_user(request: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(
        (User.email == request.identifier) | (User.username == request.identifier)
    ).first()
    
    if not user or user.hashed_password != request.password:  # In real app, verify hash
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    # In real app, generate JWT token
    return LoginResponse(
        access_token="fake-jwt-token",
        token_type="bearer",
        id=user.id,
        username=user.username
    )
