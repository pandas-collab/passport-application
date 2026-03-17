from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from backend.db.models import User
from backend.services.password_hashing_service import hash_password, verify_password
import re

class UserService:
    @staticmethod
    async def create_user(db: AsyncSession, username: str, email: str, password: str) -> User:
        # Validation
        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            raise ValueError("Username can only contain letters, numbers, and underscores")
        if len(username) < 3 or len(username) > 32:
            raise ValueError("Username must be between 3 and 32 characters")
        if len(password) < 8:
            raise ValueError("Password must be at least 8 characters")

        # Check uniqueness
        stmt = select(User).where((User.username == username) | (User.email == email))
        result = await db.execute(stmt)
        if result.scalar_one_or_none():
            raise ValueError("Username or email already exists")

        password_hash = hash_password(password)
        user = User(username=username, email=email, password_hash=password_hash)
        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user

    @staticmethod
    async def authenticate_user(db: AsyncSession, identifier: str, password: str) -> User:
        stmt = select(User).where(
            (User.username == identifier) | (User.email == identifier)
        )
        result = await db.execute(stmt)
        user = result.scalar_one_or_none()
        
        if not user or not verify_password(password, user.password_hash):
            raise ValueError("Invalid credentials")
        
        return user
