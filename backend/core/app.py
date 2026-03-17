from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api import auth, bookings, slots, health

def create_app() -> FastAPI:
    app = FastAPI(
        title="Passport Booking API",
        version="1.0.0",
        description="API for passport appointment booking system"
    )
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000", "http://localhost:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    app.include_router(auth.router, prefix="/api")
    app.include_router(bookings.router, prefix="/api")
    app.include_router(slots.router, prefix="/api")
    app.include_router(health.router, prefix="/api")
    
    return app
from backend.api.bookings import get_router as get_bookings_router
app.include_router(get_bookings_router())
