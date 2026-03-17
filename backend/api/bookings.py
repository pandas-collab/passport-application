from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime
from ..db.models import Booking, Slot, User
from ..db.session import get_session
from ..api.auth import oauth2_scheme, get_current_user

router = APIRouter()

class BookingRequest(BaseModel):
    slot_id: int

class BookingResponse(BaseModel):
    id: int
    booking_reference: str
    slot_date: str
    slot_start_time: str
    slot_end_time: str

@router.post("/", response_model=BookingResponse)
async def create_booking(
    booking: BookingRequest,
    db: Session = Depends(get_session),
    token: str = Depends(oauth2_scheme)
):
    slot = db.query(Slot).filter(Slot.id == booking.slot_id).first()
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    
    if slot.booked:
        raise HTTPException(status_code=400, detail="Slot already booked")
    
    booking_ref = f"PSP{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"
    
    db_booking = Booking(
        user_id=1,  # Placeholder - will use auth system properly
        slot_id=booking.slot_id,
        booking_reference=booking_ref
    )
    slot.booked = True
    
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    
    return {
        "id": db_booking.id,
        "booking_reference": db_booking.booking_reference,
        "slot_date": str(slot.date),
        "slot_start_time": str(slot.start_time),
        "slot_end_time": str(slot.end_time)
    }
