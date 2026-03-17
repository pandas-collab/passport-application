import os
from pydantic import BaseSettings, EmailStr

class Settings(BaseSettings):
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://user:pass@localhost/passportdb")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key")
    AWS_ACCESS_KEY_ID: str = os.getenv("AWS_ACCESS_KEY_ID", "")
    AWS_SECRET_ACCESS_KEY: str = os.getenv("AWS_SECRET_ACCESS_KEY", "")
    AWS_region: str = os.getenv("AWS_REGION", "us-east-1")
    
    class Config:
        env_file = ".env"

settings = Settings()
