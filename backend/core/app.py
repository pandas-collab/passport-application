from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api import auth, bookings, slots, health
from backend.core.config import settings

app = FastAPI(title="Passport Booking API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(auth.router, prefix="/api", tags=["auth"])
app.include_router(bookings.router, prefix="/api", tags=["bookings"])
app.include_router(slots.router, prefix="/api", tags=["slots"])
app.include_router(health.router, prefix="/api", tags=["health"])

@app.get("/")
def root():
    return {"message": "Passport Booking API is running"}
from backend.api.slots import router as slots_router
