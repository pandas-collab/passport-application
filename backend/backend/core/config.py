from functools import lru_cache
from pydantic import BaseSettings, PostgresDsn, SecretStr

class Settings(BaseSettings):
    jwt_secret: SecretStr = SecretStr("dev-change-me-please")
    jwt_algorithm: str = "HS256"
    jwt_expiry_seconds: int = 86400
    bcrypt_rounds: int = 12
    
    database_url: PostgresDsn = PostgresDsn.build(
        scheme="postgresql+asyncpg",
        user="postgres",
        password="postgres",
        host="localhost",
        port=5432,
        path="/passport",
    )
    
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings() -> Settings:
    return Settings()
