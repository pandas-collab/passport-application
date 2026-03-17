from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api import auth, slots, bookings, health
from backend.core.config import settings

def get_application() -> FastAPI:
    app = FastAPI(
        title="Passport Booking API",
        version="1.0.0",
        docs_url="/api/docs"
    )
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    app.include_router(auth.router, prefix="/api", tags=["auth"])
    app.include_router(slots.router, prefix="/api", tags=["slots"])
    app.include_router(bookings.router, prefix="/api", tags=["bookings"])
    app.include_router(health.router, prefix="/api", tags=["health"])
    
    return app
