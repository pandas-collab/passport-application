from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from sqlalchemy import select, and_
from app.db.database import get_db
from app.core.security import get_current_user
from app.models.booking import Booking
from app.models.time_slot import TimeSlot
from app.models.user import User
from app.services.email_service import EmailService
from app.core.logging import logger
from app.schemas.booking import BookingConfirmation, BookingResponse
import uuid

router = APIRouter()

@router.post("/confirm/{booking_id}", response_model=BookingResponse)
async def confirm_booking(
    booking_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    background_tasks: BackgroundTasks = BackgroundTasks()
):
    """Confirm booking with proper authorization and race condition handling"""
    
    # Validate booking ownership
    booking = db.execute(
        select(Booking).join(TimeSlot).where(
            and_(
                Booking.id == booking_id,
                Booking.user_id == current_user.id,
                Booking.status == "pending"
            )
        )
    ).scalar_one_or_none()
    
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found or unauthorized")
    
    # Lock slot for update
    slot = db.execute(
        select(TimeSlot).with_for_update().where(TimeSlot.id == booking.slot_id)
    ).scalar_one_or_none()
    
    if not slot or not slot.is_available:
        booking.status = "failed"
        db.commit()
        raise HTTPException(status_code=409, detail="Slot no longer available")
    
    try:
        # Atomic transaction
        slot.is_available = False
        booking.status = "confirmed"
        db.flush()  # Get booking ID for email
        
        # Generate secure confirmation token
        confirmation_token = str(uuid.uuid4())
        booking.confirmation_token = confirmation_token
        
        db.commit()
        
        # Send confirmation email asynchronously
        email_service = EmailService()
        background_tasks.add_task(
            email_service.send_confirmation_email,
            current_user.email,
            booking,
            slot
        )
        
        return BookingResponse(
            booking_id=booking.id,
            slot_details=slot,
            status="confirmed"
        )
        
    except Exception as e:
        db.rollback()
        logger.error(f"Booking confirmation failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Booking processing failed")
