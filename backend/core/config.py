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
