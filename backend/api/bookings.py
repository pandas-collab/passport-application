from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from backend.db.models import Booking, Slot, User
from backend.core.session import get_session
from backend.core.middleware import get_current_user
from .schemas import BookingRequest, BookingResponse

router = APIRouter(prefix="/api", tags=["bookings"])


@router.post("/bookings", response_model=BookingResponse)
async def create_booking(
    payload: BookingRequest,
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session),
):
    async with session.begin():
        slot = await session.get(Slot, payload.slot_id)
        if not slot:
            raise HTTPException(status_code=404, detail="slot not found")
        if slot.booked:
            raise HTTPException(status_code=409, detail="slot already booked")

        booking = Booking(slot_id=payload.slot_id, user_id=user.id)
        session.add(booking)

        slot.booked = True
        slot.booked_by = user.id
        await session.commit()
        await session.refresh(booking)

    return BookingResponse(
        booking_id=booking.id,
        slot_id=booking.slot_id,
        confirmed_at=booking.booked_at,
    )
