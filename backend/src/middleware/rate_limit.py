from fastapi import Request, HTTPException
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from fastapi.responses import JSONResponse
import redis

limiter = Limiter(key_func=get_remote_address)
redis_client = redis.Redis(host='localhost', port=6379, decode_responses=True)

def create_rate_limiter(app):
    app.state.limiter = limiter
    app.add_exception_handler(429, _rate_limit_exceeded_handler)
    
def limit_requests(times: int = 5, seconds: int = 60):
    return limiter.limit(f"{times}/{seconds}")
