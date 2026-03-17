from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api import auth, bookings, slots, health

def create_app() -> FastAPI:
    app = FastAPI(title="Passport Booking API")
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173"],
        allow_credentials=True,
        allow_headers=["*"],
        allow_methods=["*"],
    )
    
    app.include_router(auth.router, prefix="/api")
    app.include_router(bookings.router, prefix="/api")
    app.include_router(slots.router, prefix="/api")
    app.include_router(health.router)
    
    return app
