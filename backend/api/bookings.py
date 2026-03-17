from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from backend.db.session import get_db
from backend.db.models import Slot, Booking
from backend.core.middleware import get_current_user
from backend.db.models import User

router = APIRouter(prefix="/api/bookings")

@router.post("", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_booking(
    slot_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    # Check if slot exists and is available
    slot_query = select(Slot).where(Slot.id == slot_id)
    slot_result = await db.execute(slot_query)
    slot = slot_result.scalar_one_or_none()
    
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    
    if slot.booked:
        raise HTTPException(status_code=409, detail="Slot already booked")
    
    # Check user hasn't booked another slot on same date
    existing_booking_query = select(Booking).join(Slot).where(
        Booking.user_id == current_user.id,
        Slot.date == slot.date
    )
    existing_result = await db.execute(existing_booking_query)
    if existing_result.first():
        raise HTTPException(status_code=409, detail="Already booked a slot for this date")
    
    # Create booking
    booking = Booking(
        slot_id=slot_id,
        user_id=current_user.id
    )
    db.add(booking)
    
    # Mark slot as booked
    slot.booked = True
    slot.booked_by = current_user.id
    
    await db.commit()
    await db.refresh(booking)
    
    return {
        "booking_id": booking.id,
        "slot_id": slot_id,
        "confirmed_at": booking.booked_at.isoformat()
    }

def get_router():
    return router
