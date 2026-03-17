import datetime
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update, delete
from backend.db.models import Office
from backend.services.slot_service import SlotService


class OfficeService:
    @staticmethod
    async def create_office(session: AsyncSession, name: str, address: str) -> Office:
        office = Office(name=name, address=address)
        session.add(office)
        await session.commit()
        await session.refresh(office)
        return office

    @staticmethod
    async def update_office(
        session: AsyncSession,
        office_id: int,
        name: Optional[str] = None,
        address: Optional[str] = None
    ) -> Office:
        stmt = select(Office).where(Office.id == office_id)
        res = await session.execute(stmt)
        office = res.scalar_one()
        if name is not None:
            office.name = name
        if address is not None:
            office.address = address
        await session.commit()
        await session.refresh(office)
        return office

    @staticmethod
    async def delete_office(session: AsyncSession, office_id: int) -> None:
        stmt = delete(Office).where(Office.id == office_id)
        await session.execute(stmt)
        await session.commit()

    @staticmethod
    async def generate_slots(
        session: AsyncSession,
        office_id: int,
        start_date: datetime.date,
        durations_minutes: List[int]
    ) -> List[int]:
        day_open = datetime.time(9, 0)
        slots_data = []
        for minutes in durations_minutes:
            start_dt = datetime.datetime.combine(start_date, day_open)
            end_dt   = start_dt + datetime.timedelta(minutes=minutes)
            slots_data.append({
                "start_time": start_dt.time(),
                "end_time": end_dt.time()
            })
            day_open = end_dt.time()  # sequentially fill the morning

        inserted_ids = await SlotService.create_slots(
            session, office_id, start_date, slots_data
        )
        return inserted_ids
