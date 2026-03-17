from typing import Optional
from pydantic import PostgresDsn, Field, BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncAttrs
from sqlalchemy.orm import DeclarativeBase

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
    postgres_user: str = Field(...)
    postgres_password: str = Field(...)
    postgres_host: str = Field("localhost")
    postgres_port: int = Field(5432)
    postgres_db: str = Field("passport_booking")
    
    @property
    def sqlalchemy_database_uri(self) -> PostgresDsn:
        return PostgresDsn.build(
            scheme="postgresql+asyncpg",
            username=self.postgres_user,
            password=self.postgres_password,
            host=self.postgres_host,
            port=self.postgres_port,
            path=self.postgres_db,
        )

class Base(AsyncAttrs, DeclarativeBase):
    pass

settings = Settings()

engine = create_async_engine(
    str(settings.sqlalchemy_database_uri),
    pool_size=5,
    max_overflow=20,
    echo=False,
)
async_session = async_sessionmaker(bind=engine, expire_on_commit=False)
