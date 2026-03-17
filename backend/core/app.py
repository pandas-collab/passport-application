from fastapi import FastAPI
from backend.api import auth, bookings, slots, health

def create_app() -> FastAPI:
    app = FastAPI(title="Passport Booking API")

    app.include_router(auth.router, prefix="/api")
    app.include_router(bookings.router, prefix="/api")
    app.include_router(slots.router, prefix="/api")
    app.include_router(health.router, prefix="/api")

    return app
