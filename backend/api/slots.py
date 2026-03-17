from fastapi import APIRouter, Query
from typing import Optional

router = APIRouter()

@router.get("/slots")
async def get_slots(date: str, office_id: Optional[int] = None):
    return [{"id": 1, "office_id": office_id or 1, "date": date, "start_time": "09:00", "end_time": "10:00", "booked": False}]
