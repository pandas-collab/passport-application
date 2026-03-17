from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.routers import slots

app = FastAPI(title="Appointment Booking API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(slots.router)

@app.get("/")
def root():
    return {"message": "Appointment Booking API"}
