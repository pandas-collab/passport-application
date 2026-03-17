from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from datetime import datetime

from ..db.session import get_db
from ..db.models import Booking, Slot, User
from ..core.security import get_current_user

router = APIRouter(prefix="/api/bookings", tags=["bookings"])

class BookingRequest(BaseModel):
    slot_id: int

class BookingResponse(BaseModel):
    id: int
    slot_id: int
    user_id: int
    booking_time: datetime
    status: str

@router.post("/", response_model=BookingResponse)
async def create_booking(
    booking: BookingRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Check slot availability
    slot = await db.get(Slot, booking.slot_id)
    if not slot or slot.booked:
        raise HTTPException(status_code=400, detail="Slot not available")
    
    # Create booking
    new_booking = Booking(
        slot_id=booking.slot_id,
        user_id=current_user.id,
        booking_time=datetime.utcnow(),
        status="confirmed"
    )
    
    # Mark slot as booked
    slot.booked = True
    
    db.add(new_booking)
    await db.commit()
    await db.refresh(new_booking)
    
    return new_booking
