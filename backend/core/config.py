import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://passport:passport@localhost:5432/passport")
    AWS_REGION: str = os.getenv("AWS_REGION", "us-east-1")
    SQS_QUEUE_URL: str = os.getenv("SQS_QUEUE_URL", "")
    SES_FROM_EMAIL: str = os.getenv("SES_FROM_EMAIL", "noreply@passport.local")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-secret-key")
    VERSION: str = "0.1.0"
    ALLOWED_ORIGINS: list = ["http://localhost:5173", "http://localhost:3000"]

config = Settings()
