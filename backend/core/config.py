import os
from typing import Optional
from pydantic import BaseSettings, PostgresDsn

class Settings(BaseSettings):
    PROJECT_NAME: str = "Passport Booking"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api"
    
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 1 day
    
    POSTGRES_SERVER: str = os.getenv("POSTGRES_SERVER", "localhost")
    POSTGRES_USER: str = os.getenv("POSTGRES_USER", "passport")
    POSTGRES_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "passport")
    POSTGRES_DB: str = os.getenv("POSTGRES_DB", "passport_booking")
    
    DATABASE_URL: Optional[PostgresDsn] = None
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
