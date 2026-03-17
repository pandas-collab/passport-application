from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from datetime import datetime, timezone
import boto3

from backend.app.db.session import get_db
from backend.app.db.models import Slot, Booking
from backend.app.core.security import get_current_user
from backend.app.core.config import settings
from backend.app.schemas.booking import BookRequest, BookResponse

router = APIRouter()

@router.post("/book", response_model=BookResponse)
async def book_slot(
    body: BookRequest,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    # Fetch the slot
    slot_stmt = select(Slot).where(Slot.id == body.slot_id)
    result = await db.execute(slot_stmt)
    slot = result.scalar_one_or_none()
    
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")
    
    if slot.booked:
        raise HTTPException(status_code=409, detail="Slot already booked")
    
    # Update slot as booked
    slot.booked = True
    slot.booked_by = current_user.id
    
    # Create booking
    booking = Booking(slot_id=slot.id, user_id=current_user.id)
    db.add(booking)
    
    # Flush to get booking ID
    await db.flush()
    
    # Send email via SQS
    try:
        sqs = boto3.client(
            "sqs",
            region_name=settings.AWS_REGION,
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY
        )
        sqs.send_message(
            QueueUrl=settings.SQS_EMAIL_QUEUE_URL,
            MessageBody=f'{{"to":"{body.user_email}","slot_id":{slot.id}}}',
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail="Email enqueue failed"
        )
    
    await db.commit()
    
    return BookResponse(
        booking_id=booking.id,
        slot_id=slot.id,
        confirmed_at=booking.booked_at.astimezone(timezone.utc)
    )

# Also include the GET /slots endpoint from the existing pattern
from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import date, time

class SlotResponse(BaseModel):
    id: int
    office_id: int
    date: date
    start_time: time
    end_time: time
    booked: bool

@router.get("/", response_model=List[SlotResponse])
async def list_slots(
    date: Optional[date] = None,
    office_id: Optional[int] = None,
    db: AsyncSession = Depends(get_db)
):
    query = select(Slot)
    
    if date:
        query = query.where(Slot.date == date)
    if office_id:
        query = query.where(Slot.office_id == office_id)
    
    result = await db.execute(query)
    slots = result.scalars().all()
    
    return [SlotResponse(
        id=s.id,
        office_id=s.office_id,
        date=s.date,
        start_time=s.start_time,
        end_time=s.end_time,
        booked=s.booked
    ) for s in slots]
