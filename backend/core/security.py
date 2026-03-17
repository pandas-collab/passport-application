from __future__ import annotations
import os
from datetime import datetime, timedelta, timezone
from typing import Any, Dict

import jwt
from passlib.context import CryptContext

# singleton pwd context
_pwd_ctx = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(plain: str) -> str:
    return _pwd_ctx.hash(plain)


def verify_password(plain: str, hashed: str) -> bool:
    return _pwd_ctx.verify(plain, hashed)


SECRET_KEY = os.getenv("SECRET_KEY", "dev_not_secret")
ACCESS_TOKEN_EXPIRE_MINUTES = 15


def create_token(*, user_id: int) -> str:
    now = datetime.now(timezone.utc)
    to_encode: Dict[str, Any] = {"sub": user_id, "exp": now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)}
    return jwt.encode(to_encode, SECRET_KEY, algorithm="HS256")


def decode_token(token: str) -> int | None:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return int(payload.get("sub"))
    except Exception:
        return None
