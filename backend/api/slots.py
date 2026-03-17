from typing import List
from datetime import date
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel

from backend.db.session import AsyncSessionLocal
from backend.db.crud import list_slots
from backend.db.models import Slot as SlotModel

router = APIRouter(prefix="/api", tags=["slots"])


class SlotResponse(BaseModel):
    id: int
    office_id: int
    date: date
    start_time: str
    end_time: str
    booked: bool
    
    class Config:
        from_attributes = True


@router.get("/slots", response_model=List[SlotResponse])
async def get_slots(
    date: date = Query(..., description="Date in YYYY-MM-DD format"),
    office_id: int = Query(None, description="Filter by office ID")
):
    async with AsyncSessionLocal() as session:
        slots = await list_slots(session, date, office_id)
        return slots
