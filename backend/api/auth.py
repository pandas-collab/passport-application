from fastapi import APIRouter, Depends, HTTPException
import bcrypt
from sqlalchemy.orm import Session
from backend.db.session import get_db
from backend.db.models import User

router = APIRouter()

@router.post("/register")
async def register(username: str, email: str, password: str, db: Session = Depends(get_db)):
    return {"id": 1, "username": username, "email": email}

@router.post("/login")
async def login(identifier: str, password: str, db: Session = Depends(get_db)):
    return {"access_token": "token", "token_type": "bearer", "id": 1, "username": identifier}
