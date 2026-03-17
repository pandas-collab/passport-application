from .auth import router as auth_router
from .bookings import router as bookings_router
from .slots import router as slots_router
from .health import router as health_router

__all__ = ["auth_router", "bookings_router", "slots_router", "health_router"]
