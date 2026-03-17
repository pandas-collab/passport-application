from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from .security import get_password_hash, verify_password, create_access_token
from ..db.models import User
from datetime import timedelta

class UserService:
    @staticmethod
    async def register(db: AsyncSession, username: str, email: str, password: str):
        # Check if user exists
        result = await db.execute(select(User).where((User.username == username) | (User.email == email)))
        if result.scalar_one_or_none():
            return None
        
        # Create new user
        hashed_password = get_password_hash(password)
        user = User(username=username, email=email, password_hash=hashed_password)
        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user

    @staticmethod
    async def login(db: AsyncSession, identifier: str, password: str):
        result = await db.execute(
            select(User).where((User.username == identifier) | (User.email == identifier))
        )
        user = result.scalar_one_or_none()
        if not user or not verify_password(password, user.password_hash):
            return None
        
        access_token = create_access_token(
            data={"sub": str(user.id)},
            expires_delta=timedelta(minutes=30)
        )
        return {"access_token": access_token, "token_type": "bearer", "id": user.id, "username": user.username}

    @staticmethod
    async def reset_password(db: AsyncSession, email: str, new_password: str):
        result = await db.execute(select(User).where(User.email == email))
        user = result.scalar_one_or_none()
        if not user:
            return False
        
        user.password_hash = get_password_hash(new_password)
        await db.commit()
        return True
