from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from datetime import date

from ..db.session import get_db
from ..db.models import Slot
from ..core.security import get_current_user

router = APIRouter(prefix="/api/slots", tags=["slots"])

@router.get("/")
async def get_slots(
    date_param: date = Query(..., alias="date"),
    office_id: int = Query(None, description="Office filter"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    query = select(Slot).where(Slot.date == date_param)
    if office_id:
        query = query.where(Slot.office_id == office_id)
    
    result = await db.execute(query)
    slots = result.scalars().all()
    
    return [{"id": s.id, "office_id": s.office_id, "date": s.date, 
             "start_time": s.start_time, "end_time": s.end_time, 
             "booked": s.booked} for s in slots]
