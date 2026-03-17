from pydantic import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Database
    DATABASE_URL: Optional[str] = "postgresql+asyncpg://user:pass@localhost/passport_booking"
    
    class Config:
        env_file = ".env"

settings = Settings()
