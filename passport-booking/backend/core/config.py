from pydantic import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://user:pass@localhost/passport_db"
    secret_key: str = "dev-secret-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    aws_region: str = "us-east-1"
    
    class Config:
        env_file = ".env"

settings = Settings()
