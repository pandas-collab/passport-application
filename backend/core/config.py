from pydantic import BaseSettings, AnyUrl
from typing import Optional

class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://user:pass@localhost/passport_db"
    secret_key: str = "CHANGE_ME_IN_PRODUCTION"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    class Config:
        env_file = ".env"
        
settings = Settings()

import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://user:pass@localhost:5432/passport_booking")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-secret")
    
settings = Settings()
