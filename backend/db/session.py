from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import declarative_base
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://postgres:pass@localhost/passport")

engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = lambda: AsyncSession(engine)

Base = declarative_base()
