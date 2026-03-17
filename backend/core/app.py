from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.core.config import settings
from backend.core.middleware import (
    AuthMiddleware,
    RequestLoggerMiddleware,
    ErrorHandlerMiddleware
)

def create_app() -> FastAPI:
    app = FastAPI(
        title="Passport Booking API",
        version="1.0.0",
        openapi_url="/openapi.json"
    )
    
    # CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Custom middleware stack
    app.add_middleware(RequestLoggerMiddleware)
    app.add_middleware(AuthMiddleware)
    app.add_middleware(ErrorHandlerMiddleware)
    
    return app
