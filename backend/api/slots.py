from typing import Optional
from fastapi import APIRouter, Query, HTTPException, status
from pydantic import BaseModel
from sqlalchemy import select, CheckConstraint
from sqlalchemy.exc import SQLAlchemyError
from datetime import date

from backend.db.session import async_session
from backend.db.models import Slot

router = APIRouter(prefix="/api")


class SlotOut(BaseModel):
    id: int
    office_id: int
    date: date
    start_time: str
    end_time: str
    booked: bool

    class Config:
        orm_mode = True


@router.get("/slots", response_model=list[SlotOut])
async def get_slots(
    date: date = Query(..., description="YYYY-MM-DD"),
    office_id: Optional[int] = Query(None),
):
    """
    Return list of slots for the specified date and optional office_id.
    """
    async with async_session() as session:
        stmt = select(Slot).where(Slot.date == date)
        if office_id is not None:
            stmt = stmt.where(Slot.office_id == office_id)

        res = await session.execute(stmt)
        rows = res.scalars().all()

    return [
        SlotOut(
            id=row.id,
            office_id=row.office_id,
            date=row.date,
            start_time=row.start_time.isoformat()[:8],  # HH:MM:SS
            end_time=row.end_time.isoformat()[:8],
            booked=row.booked,
        )
        for row in rows
    ]
