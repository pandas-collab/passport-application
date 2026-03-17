from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from backend.src.api import auth
from backend.src.core.database import engine
from backend.src.models import user
from backend.src.middleware.rate_limit import create_rate_limiter

user.Base.metadata.create_all(bind=engine)

app = FastAPI(title="User Management API", version="1.0.0")

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://your-frontend-domain.com"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# Security headers
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["localhost", "127.0.0.1", "your-domain.com"]
)

# Rate limiting
create_rate_limiter(app)

app.include_router(auth.router)

@app.get("/")
async def root():
    return {"message": "User Management API is running"}
