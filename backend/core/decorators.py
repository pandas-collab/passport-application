"""
FastAPI route decorator to enforce authentication.
Assumes AuthMiddleware already populated request.state.user_id.
"""
from functools import wraps
from fastapi import Request, HTTPException


def auth_required(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        req = None
        # Locate Request instance in args or kwargs
        for arg in args:
            if isinstance(arg, Request):
                req = arg
                break
        if not req:
            for _, v in kwargs.items():
                if isinstance(v, Request):
                    req = v
                    break
        if not req or not getattr(req.state, "user_id", None):
            raise HTTPException(status_code=401, detail="Not authenticated")
        return await func(*args, **kwargs)
    return wrapper
