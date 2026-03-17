from fastapi.middleware.cors import CORSMiddleware
from backend.core.config import get_settings

settings = get_settings()

def setup_cors(app):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173", "http://localhost:3000"],
        allow_credentials=True,
        allow_headers=["*"],
        allow_methods=["*"]
    )
