from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from datetime import date
from typing import List
from ..db.models import Slot
from ..db.session import get_session
from pydantic import BaseModel

router = APIRouter()

class SlotResponse(BaseModel):
    id: int
    office_id: int
    date: date
    start_time: str
    end_time: str
    booked: bool

@router.get("/", response_model=List[SlotResponse])
async def list_slots(
    date: date = Query(...),
    office_id: int = Query(None),
    db: Session = Depends(get_session)
):
    query = db.query(Slot).filter(Slot.date == date)
    if office_id:
        query = query.filter(Slot.office_id == office_id)
    return query.filter(Slot.booked == False).all()
