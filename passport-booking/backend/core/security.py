from datetime import datetime, timezone, timedelta
from typing import Any, Dict
from jose import jwt
from passlib.hash import bcrypt
from .config import get_settings

settings = get_settings()

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.verify(plain_password, hashed_password)

def hash_password(password: str) -> str:
    return bcrypt.hash(password, rounds=settings.bcrypt_rounds)

def create_access_token(user_id: int) -> str:
    now = datetime.now(timezone.utc)
    to_encode = {
        "sub": user_id,
        "exp": now + timedelta(seconds=settings.jwt_expiry_seconds),
        "iat": int(now.timestamp())
    }
    return jwt.encode(
        to_encode,
        settings.jwt_secret.get_secret_value(),
        algorithm=settings.jwt_algorithm
    )

def decode_access_token(token: str) -> Dict[str, Any]:
    try:
        return jwt.decode(
            token,
            settings.jwt_secret.get_secret_value(),
            algorithms=[settings.jwt_algorithm]
        )
    except Exception:
        return {}
