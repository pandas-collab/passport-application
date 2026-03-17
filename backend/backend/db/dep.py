from sqlalchemy.ext.asyncio import AsyncSession
from backend.db.session import AsyncSessionLocal

async def async_session() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        yield session
