from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import date
from typing import List, Optional
from backend.db.session import get_db

router = APIRouter()

class SlotResponse(BaseModel):
    id: int
    office_id: int
    date: date
    start_time: str
    end_time: str
    booked: bool

@router.get("/slots", response_model=List[SlotResponse])
async def get_slots(
    date: date = Query(...),
    office_id: Optional[int] = Query(None),
    db: AsyncSession = Depends(get_db)
):
    return []
