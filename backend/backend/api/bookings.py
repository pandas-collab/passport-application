from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import and_
from sqlalchemy.orm import Session
from backend.db.models import Slot
from backend.core.database import get_db
from backend.core.security import get_current_user
from backend.schemas.slot_schemas import SlotOut, BookingRequest, BookingOut
from datetime import date
from pydantic import parse_obj_as
import uuid

router = APIRouter(prefix="/api")

@router.get("/slots", response_model=list[SlotOut])
async def get_slots(
    date: date = Query(...),
    office_id: int = Query(None),
    db: Session = Depends(get_db)
):
    filters = [Slot.date == date]
    if office_id is not None:
        filters.append(Slot.office_id == office_id)
    slots = db.query(Slot).filter(and_(*filters)).all()
    return slots

@router.post("/bookings", response_model=BookingOut)
async def book_slot(
    body: BookingRequest,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user)
):
    slot = db.query(Slot).get(body.slot_id)
    if not slot:
        raise HTTPException(404, "slot not found")
    if slot.booked:
        raise HTTPException(409, "slot already booked")
    slot.booked = True
    slot.booked_by = user_id
    from backend.db.models import Booking
    booking = Booking(slot_id=slot.id, user_id=user_id)
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking
