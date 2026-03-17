from fastapi import APIRouter, Depends, Path, Query
from sqlalchemy.ext.asyncio import AsyncSession
from db.session import get_db
from typing import List
import datetime
from services.slot_service import SlotService

router = APIRouter(prefix="/api/slots", tags=["slots"])

@router.get("/{office_id}/{date}", response_model=List[dict])
async def get_slots(
    office_id: int = Path(...),
    date: datetime.date = Path(...)
):
    from db.session import async_session
    async with async_session() as db:
        slots = await SlotService.get_slots_by_date(db, office_id, date)
        return [
            {
                "id": s.id,
                "office_id": s.office_id,
                "date": s.date,
                "start_time": s.start_time.isoformat(),
                "end_time": s.end_time.isoformat(),
                "booked": s.booked,
            }
            for s in slots
        ]
