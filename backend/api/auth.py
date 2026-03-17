from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend.core.security import verify_password, get_password_hash, create_access_token
from backend.db import models
from pydantic import BaseModel, EmailStr
from typing import Union

router = APIRouter()

class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str

class LoginRequest(BaseModel):
    identifier: str  # username or email
    password: str

@router.post("/register")
async def register(request: RegisterRequest):
    # Placeholder for actual registration logic
    return {"id": 1, "username": request.username, "email": request.email}

@router.post("/login")
async def login(request: LoginRequest):
    # Placeholder for actual login logic
    return {"access_token": "fake_token", "token_type": "bearer", "id": 1, "username": "demo"}
