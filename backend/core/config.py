from pydantic import BaseSettings, PostgresDsn
import os

class Settings(BaseSettings):
    DATABASE_URL: PostgresDsn = "postgresql://booking:booking@localhost:5432/passport_booking"
    SECRET_KEY: str = "change-this-in-production"
    ALGORITHM: str = "HS256" 
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    AWS_ACCESS_KEY_ID: str
    AWS_SECRET_ACCESS_KEY: str
    AWS_REGION: str = "us-east-1"
    AWS_SES_FROM_EMAIL: str = "noreply@passport.local"
    AWS_SQS_QUEUE_URL: str
    
    ENV: str = "development"

    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
