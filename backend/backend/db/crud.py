from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.db.models import User
from backend.schemas.auth import RegisterRequest

async def create_user(db: AsyncSession, obj_in: RegisterRequest) -> User:
    from backend.core.security import hash_password
    
    user = User(
        username=obj_in.username,
        email=obj_in.email,
        password_hash=hash_password(obj_in.password)
    )
    
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

async def get_user_by_email(db: AsyncSession, email: str) -> User | None:
    stmt = select(User).where(User.email == email)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()

async def get_user_by_username(db: AsyncSession, username: str) -> User | None:
    stmt = select(User).where(User.username == username)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()

async def get_user_by_id(db: AsyncSession, user_id: int) -> User | None:
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()
