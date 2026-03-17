from fastapi import FastAPI
from backend.api import auth, bookings, slots, health
from backend.core.app import create_app

app = create_app()

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(bookings.router, prefix="/api", tags=["bookings"])
app.include_router(slots.router, prefix="/api", tags=["slots"])
app.include_router(health.router, prefix="/api", tags=["health"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
