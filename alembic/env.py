from logging.config import fileConfig
from sqlalchemy import pool
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine
from alembic import context
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from backend.db.models import Base

config = context.config
fileConfig(config.config_file_name)
target_metadata = Base.metadata

def run_migrations_online():
    connectable = create_async_engine(
        config.get_main_option("sqlalchemy.url"),
        poolclass=pool.NullPool,
    )

    async def do_run_migrations():
        async with connectable.begin() as connection:
            await connection.run_sync(context.run_migrations)

    import asyncio
    asyncio.run(do_run_migrations())

run_migrations_online()
