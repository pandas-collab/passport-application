from pydantic import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Database
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "postgres"
    POSTGRES_DB: str = "passport_booking"
    
    # Security
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # AWS
    AWS_ACCESS_KEY_ID: str
    AWS_SECRET_ACCESS_KEY: str
    AWS_REGION: str = "us-east-1"
    SES_FROM_EMAIL: str
    
    # Database URL
    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}/{self.POSTGRES_DB}"

settings = Settings()

    # Password reset configuration
    frontend_reset_password_url: str = Field(default="http://localhost:5173/reset-password", env="FRONTEND_RESET_PASSWORD_URL")
    aws_sqs_queue_password_reset_url: str = Field(default="password-reset-webhook", env="AWS_SQS_QUEUE_PASSWORD_RESET_URL")
