from typing import List, Optional
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import date
from backend.db.models import Slot, Booking, User

async def list_slots(
    session: AsyncSession, 
    target_date: date, 
    office_id: Optional[int] = None
) -> List[Slot]:
    stmt = select(Slot).where(Slot.date == target_date)
    if office_id is not None:
        stmt = stmt.where(Slot.office_id == office_id)
    result = await session.execute(stmt)
    return list(result.scalars().all())

async def create_slot_db(
    session: AsyncSession,
    *,
    office_id: int,
    date: date,
    start_time: str,
    end_time: str
) -> Slot:
    from datetime import datetime
    start_dt = datetime.strptime(start_time, "%H:%M:%S").time()
    end_dt = datetime.strptime(end_time, "%H:%M:%S").time()
    
    slot = Slot(
        office_id=office_id,
        date=date,
        start_time=start_dt,
        end_time=end_dt
    )
    session.add(slot)
    await session.commit()
    await session.refresh(slot)
    return slot

async def book_slot(
    session: AsyncSession,
    slot_id: int,
    user_id: int
) -> Booking:
    # First check if slot exists and is available
    stmt = select(Slot).where(Slot.id == slot_id).with_for_update()
    result = await session.execute(stmt)
    slot = result.scalar_one_or_none()
    
    if not slot:
        raise ValueError("Slot not found")
    
    if slot.booked:
        raise ValueError("Slot already booked")
    
    # Update slot
    slot.booked = True
    slot.booked_by = user_id
    
    # Create booking
    booking = Booking(slot_id=slot_id, user_id=user_id)
    session.add(booking)
    await session.commit()
    await session.refresh(booking)
    
    return booking

async def get_user_by_id(session: AsyncSession, user_id: int) -> Optional[User]:
    stmt = select(User).where(User.id == user_id)
    result = await session.execute(stmt)
    return result.scalar_one_or_none()
