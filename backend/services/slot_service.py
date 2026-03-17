from typing import List, Optional
from datetime import date
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from backend.db.models import Slot
from backend.db.session import get_db


class SlotService:
    @staticmethod
    async def fetch_slots_for_date(session: AsyncSession, target_date: date, office_id: Optional[int] = None) -> List[Slot]:
        query = select(Slot).where(Slot.date == target_date)
        if office_id:
            query = query.where(Slot.office_id == office_id)
        result = await session.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def book_slot(session: AsyncSession, slot_id: int, user_id: int) -> bool:
        query = select(Slot).where(Slot.id == slot_id, Slot.booked == False)
        result = await session.execute(query)
        slot = result.scalars().first()
        if not slot:
            return False
        slot.booked = True
        slot.user_id = user_id
        await session.commit()
        return True
