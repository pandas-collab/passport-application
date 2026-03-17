import pytest, asyncio
from sqlalchemy import insert
from db.models import Slot
from services.slot_service import SlotService
from core.config import settings
from datetime import date, time

@pytest.mark.asyncio
async def test_get_slots_by_date(db_session):
    await db_session.execute(
        insert(Slot).values(
            office_id=1, date=date(2025,7,1), start_time=time(9), end_time=time(9,30)
        )
    )
    await db_session.commit()
    slots = await SlotService.get_slots_by_date(db_session, 1, date(2025,7,1))
    assert len(slots) == 1
    assert slots[0].start_time == time(9)

@pytest.mark.asyncio
async def test_book_slot_success(db_session):
    from db.models import User
    user = User(username="u", email="u@x.com", password_hash="s")
    db_session.add(user)
    await db_session.flush()
    res = await db_session.execute(
        insert(Slot).values(
            office_id=1, date=date(2025,7,1), start_time=time(10), end_time=time(10,30)
        ).returning(Slot.id)
    )
    slot_id = res.scalar_one()
    await db_session.commit()
    bid = await SlotService.book_slot(db_session, slot_id, user.id)
    assert bid == slot_id
