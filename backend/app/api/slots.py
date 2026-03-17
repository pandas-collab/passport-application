"""
passport-booking - slot API endpoints
"""
from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from backend.db.models import Slot
from backend.db.session import get_db

router = APIRouter(prefix="/slots", tags=["slots"])


@router.get(
    "/",
    response_model=list[
        dict[
            str,
            int | str | bool,
        ]
    ],
)
async def get_slots(
    date: Optional[str] = Query(
        None,
        description="ISO date YYYY-MM-DD",
        regex=r"\d{4}-\d{2}-\d{2}",
    ),
    office_id: Optional[int] = Query(
        None,
        description="office_id filter",
    ),
    db: AsyncSession = Depends(get_db),
) -> list[dict[str, int | str | bool]]:
    """
    Retrieve every slot, optionally filtered by date and/or office_id.
    """
    stmt = select(Slot)

    if date is not None:
        stmt = stmt.where(Slot.date == date)

    if office_id is not None:
        stmt = stmt.where(Slot.office_id == office_id)

    result = await db.execute(stmt)
    rows = result.scalars().all()

    return [
        {
            "id": row.id,
            "office_id": row.office_id,
            "date": str(row.date),
            "start_time": str(row.start_time),
            "end_time": str(row.end_time),
            "booked": row.booked,
        }
        for row in rows
    ]
