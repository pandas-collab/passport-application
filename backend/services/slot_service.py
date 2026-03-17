from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, update
from db.models import Slot
import datetime

class SlotService:
    @staticmethod
    async def get_slots_by_date(db: AsyncSession, office_id: int, date: datetime.date):
        res = await db.execute(
            select(Slot).where(and_(Slot.office_id == office_id, Slot.date == date))
        )
        return res.scalars().all()

    @staticmethod
    async def book_slot(db: AsyncSession, slot_id: int, user_id: int):
        stmt = (
            update(Slot)
            .where(and_(Slot.id == slot_id, Slot.booked == False))
            .values(booked=True, booked_by=user_id)
            .returning(Slot.id)
        )
        res = await db.execute(stmt)
        await db.commit()
        row = res.fetchone()
        if not row:
            return None
        return row[0]
