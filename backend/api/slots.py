from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, time, timedelta

from backend.db.session import get_db
from backend.db.models import Slot

router = APIRouter()

class CreateSlotRequest(BaseModel):
    date: str = Field(..., description="Date in YYYY-MM-DD format")
    slot_duration: int = Field(..., gt=0, description="Slot duration in minutes")

class CreateSlotResponse(BaseModel):
    id: int
    office_id: int
    date: str
    start_time: str
    end_time: str
    booked: bool

@router.post("/api/slots/create", response_model=CreateSlotResponse, status_code=201)
async def create_slot(
    request: CreateSlotRequest,
    db: AsyncSession = Depends(get_db)
):
    """Create a new time slot."""
    try:
        slot_date = datetime.strptime(request.date, "%Y-%m-%d").date()
    except ValueError:
        raise HTTPException(status_code=422, detail="Invalid date format. Use YYYY-MM-DD")
    
    # For MVP, create slot starting at 09:00
    slot_start = time(9, 0)
    slot_end = (datetime.combine(slot_date, slot_start) + 
                timedelta(minutes=request.slot_duration)).time()
    
    slot = Slot(
        office_id=1,  # Fixed office for MVP
        date=slot_date,
        start_time=slot_start,
        end_time=slot_end,
        booked=False
    )
    
    db.add(slot)
    await db.commit()
    await db.refresh(slot)
    
    return CreateSlotResponse(
        id=slot.id,
        office_id=slot.office_id,
        date=str(slot.date),
        start_time=slot.start_time.isoformat(),
        end_time=slot.end_time.isoformat(),
        booked=slot.booked
    )
