from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel

from backend.db.session import AsyncSessionLocal
from backend.db.crud import book_slot, get_user_by_id
from backend.core.exceptions import BookingConflictHTTPException
from backend.api.dependencies import get_current_user
from backend.db.models import User
from backend.services.sqs_client import publish_booking_event

router = APIRouter(prefix="/api", tags=["bookings"])


class BookingRequest(BaseModel):
    slot_id: int


class BookingResponse(BaseModel):
    booking_id: int
    slot_id: int
    confirmed_at: datetime


@router.post("/bookings", response_model=BookingResponse)
async def create_booking(
    booking_request: BookingRequest,
    current_user: User = Depends(get_current_user)
):
    async with AsyncSessionLocal() as session:
        try:
            booking = await book_slot(
                session, 
                booking_request.slot_id, 
                current_user.id
            )
        except ValueError as e:
            if str(e) == "Slot already booked":
                raise BookingConflictHTTPException()
            elif str(e) == "Slot not found":
                raise HTTPException(status_code=404, detail="Slot not found")
            else:
                raise
        
        # Publish booking event to SQS
        await publish_booking_event(
            slot_id=booking.slot_id,
            user_id=current_user.id,
            email=current_user.email
        )
        
        return BookingResponse(
            booking_id=booking.id,
            slot_id=booking.slot_id,
            confirmed_at=booking.booked_at
        )
