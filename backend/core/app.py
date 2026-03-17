from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.auth import router as auth_router
from api.slots import router as slots_router
from api.bookings import router as bookings_router
from api.health import router as health_router

def create_app() -> FastAPI:
    app = FastAPI(
        title="Passport Booking API",
        version="1.0.0",
        description="Passport appointment booking system"
    )
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000", "http://localhost:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    app.include_router(auth_router)
    app.include_router(slots_router)
    app.include_router(bookings_router)
    app.include_router(health_router)
    
    return app

app = create_app()
