from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from backend.db.session import get_db
from backend.db.models import Slot
from typing import List, Optional
from datetime import date

router = APIRouter()

@router.get("/api/slots")
def get_slots(
    date_param: date = Query(..., alias="date"),
    office_id: Optional[int] = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(Slot).filter(Slot.date == date_param)
    if office_id:
        query = query.filter(Slot.office_id == office_id)
    
    slots = query.all()
    return [{
        "id": slot.id,
        "office_id": slot.office_id,
        "date": slot.date,
        "start_time": slot.start_time,
        "end_time": slot.end_time,
        "booked": slot.booked
    } for slot in slots]
