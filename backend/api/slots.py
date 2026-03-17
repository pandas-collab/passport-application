from fastapi import APIRouter, Query
from typing import List, Optional
from pydantic import BaseModel
from datetime import date, time

router = APIRouter()

class SlotResponse(BaseModel):
    id: int
    office_id: int
    date: date
    start_time: time
    end_time: time
    booked: bool

@router.get("/slots", response_model=List[SlotResponse])
async def get_slots(
    date: date,
    office_id: Optional[int] = Query(None)
):
    # Placeholder - return empty array
    return []
