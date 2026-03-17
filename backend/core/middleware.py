"""
JWT authentication middleware for the passport-booking API.
"""
import os
import jwt
from jwt.exceptions import PyJWTError
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from backend.db.models import User
from backend.core.database import AsyncSessionLocal

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "dev-secret-change-me")
ALGORITHM = "HS256"


class AuthMiddleware(BaseHTTPMiddleware):
    """
    Validates JWT from Authorization: Bearer <token>.
    On success, attaches user_id to request.state.user_id.
    Skips OPTIONS and public routes.
    """
    public_routes = {"/api/register", "/api/login", "/api/docs"}

    async def dispatch(self, request: Request, call_next):
        path = request.url.path
        if request.method == "OPTIONS" or path in self.public_routes:
            return await call_next(request)

        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            raise HTTPException(status_code=401, detail="Not authenticated")

        token = auth_header[len("Bearer "):].strip()
        try:
            payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[ALGORITHM])
            user_id = int(payload["sub"])
            exp = int(payload["exp"])
        except (PyJWTError, KeyError, ValueError):
            raise HTTPException(status_code=401, detail="Invalid token")

        # minimal async verification: check user exists
        async with AsyncSessionLocal() as session:
            user = await session.get(User, user_id)
            if not user:
                raise HTTPException(status_code=401, detail="User not found")
            request.state.user_id = user_id

        response = await call_next(request)
        return response
