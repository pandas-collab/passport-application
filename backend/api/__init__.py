from fastapi import APIRouter
from .auth import router as auth_router
from .slots import router as slots_router
from .bookings import router as bookings_router
from .health import router as health_router

router = APIRouter()
router.include_router(auth_router, prefix="/api", tags=["auth"])
router.include_router(slots_router, prefix="/api", tags=["slots"])
router.include_router(bookings_router, prefix="/api", tags=["bookings"])
router.include_router(health_router, prefix="/api", tags=["health"])
from .password_reset import router as reset_router
