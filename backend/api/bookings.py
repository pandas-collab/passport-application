from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
import uuid

from db.session import get_db
from db.models import Booking, Slot, User

router = APIRouter(prefix="/api/bookings", tags=["bookings"])

@router.post("/")
async def create_booking(booking_data: dict, db: Session = Depends(get_db)):
    """Create a new booking for a slot"""
    try:
        slot_id = booking_data.get("slot_id")
        user_id = booking_data.get("user_id")
        
        if not slot_id or not user_id:
            raise HTTPException(
                status_code=400,
                detail="slot_id and user_id are required"
            )
        
        # Check if slot exists and is available
        slot = db.query(Slot).filter(Slot.id == slot_id).first()
        if not slot:
            raise HTTPException(status_code=404, detail="Slot not found")
        
        if slot.booked:
            raise HTTPException(status_code=400, detail="Slot is already booked")
        
        # Create booking
        booking = Booking(
            slot_id=slot_id,
            user_id=user_id,
            booking_reference=str(uuid.uuid4())[:8].upper(),
            created_at=datetime.utcnow()
        )
        
        # Mark slot as booked
        slot.booked = True
        
        db.add(booking)
        db.commit()
        db.refresh(booking)
        
        return {
            "id": booking.id,
            "booking_reference": booking.booking_reference,
            "date": slot.date,
            "start_time": slot.start_time,
            "end_time": slot.end_time,
            "office_id": slot.office_id
        }
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
