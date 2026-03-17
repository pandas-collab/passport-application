from fastapi import APIRouter

router = APIRouter()

@router.post("/bookings")
async def create_booking():
    return {"booking_id": 1, "status": "confirmed"}
