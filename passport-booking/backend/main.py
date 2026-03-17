from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.api import auth
from backend.app.db.base import Base
from backend.app.db.session import engine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="User Auth API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "User Authentication API is running"}
