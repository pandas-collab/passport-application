from pydantic import BaseSettings, PostgresDsn

class Settings(BaseSettings):
    database_url: PostgresDsn = "postgresql+asyncpg://postgres:postgres@localhost:5432/passport_booking"
    secret_key: str = "dev-secret-key-change-in-prod"
    aws_region: str = "us-east-1"
    lambda_role_arn: str = ""
    sqs_queue_url: str = ""
    ses_from_email: str = ""

    class Config:
        env_file = ".env"

settings = Settings()
def get_settings(): return settings
