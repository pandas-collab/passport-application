from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from datetime import date, datetime
import pytz

from ..database import get_db
from ..models.appointment import Appointment
from ..schemas.appointment import AppointmentResponse, AppointmentCreate

router = APIRouter(prefix="/api", tags=["slots"])

@router.get("/slots", response_model=List[AppointmentResponse])
async def get_available_slots(
    date_filter: date = Query(..., description="Date to fetch slots for"),
    db: Session = Depends(get_db)
):
    try:
        # Get all slots for the date
        slots = db.query(Appointment).filter(
            Appointment.date == date_filter,
            Appointment.is_booked == False
        ).all()
        
        return slots
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/bookings", response_model=AppointmentResponse)
async def create_booking(booking: AppointmentCreate, db: Session = Depends(get_db)):
    try:
        # Check for existing booking for slot
        existing = db.query(Appointment).filter(
            Appointment.date == booking.date,
            Appointment.time_slot == booking.time_slot,
            Appointment.is_booked == True
        ).first()
        
        if existing:
            raise HTTPException(status_code=409, detail="Slot already booked")
        
        # Create new appointment
        db_appointment = Appointment(**booking.dict())
        db.add(db_appointment)
        db.commit()
        db.refresh(db_appointment)
        
        return db_appointment
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
