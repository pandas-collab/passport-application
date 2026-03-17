from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api import auth, slots, bookings, health
from backend.core import config
from backend.core.middleware import add_process_time_header
from backend.db.session import engine
from backend.db.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Passport Booking API", version=config.VERSION)
app.add_middleware(
    CORSMiddleware,
    allow_origins=config.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.middleware("http")(add_process_time_header)

app.include_router(auth.router, prefix="/api", tags=["auth"])
app.include_router(slots.router, prefix="/api", tags=["slots"])
app.include_router(bookings.router, prefix="/api", tags=["bookings"])
app.include_router(health.router, prefix="/api", tags=["health"])
