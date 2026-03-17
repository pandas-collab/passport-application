from fastapi import FastAPI
from ..api import auth, slots, bookings, health

def create_app() -> FastAPI:
    app = FastAPI(title="Passport Booking API", version="1.0.0")
    
    app.include_router(auth.router)
    app.include_router(slots.router)
    app.include_router(bookings.router)
    app.include_router(health.router)
    
    return app
