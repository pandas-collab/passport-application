from datetime import date
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from backend.db.models import Slot
from backend.core.session import get_session
from .schemas import SlotResponse

router = APIRouter(prefix="/api", tags=["slots"])


def pagination(skip: int = 0, limit: int = Query(default=20, ge=1, le=100)):
    return {"skip": (skip - 1) * limit if skip > 0 else 0, "limit": limit}


@router.get("/slots", response_model=List[SlotResponse])
async def list_slots(
    date_filter: date = Query(..., alias="date"),
    office_id: Optional[int] = Query(None, alias="office_id"),
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    session: AsyncSession = Depends(get_session),
):
    stmt = Slot.__table__.select().where(Slot.date == date_filter)
    if office_id is not None:
        stmt = stmt.where(Slot.office_id == office_id)

    total = await session.execute(stmt.with_only_columns(Slot.id))
    total_count = len(total.all())

    offset = (page - 1) * size
    stmt = stmt.offset(offset).limit(size)
    res = await session.execute(stmt)

    slots = []
    for row in res:
        obj = dict(row._mapping)
        slots.append(
            SlotResponse(
                id=obj["id"],
                office_id=obj["office_id"],
                date=obj["date"],
                start_time=obj["start_time"],
                end_time=obj["end_time"],
                booked=obj["booked"],
            )
        )

    return slots
