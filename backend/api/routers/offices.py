from typing import List
from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, insert, update, delete
from backend.db.base import get_session
from backend.db.models import offices, slots
from backend.api.auth import current_user
from pydantic import BaseModel

router = APIRouter(prefix="/api/offices", tags=["offices"])

class OfficeIn(BaseModel):
    office_name: str
    address: str
    open_time: str
    close_time: str
    slot_duration_minutes: int

class OfficeOut(OfficeIn):
    id: int

class GenerateSlotsIn(BaseModel):
    date: str  # ISO YYYY-MM-DD

class GenerateSlotsOut(BaseModel):
    generated_count: int

@router.get("", response_model=List[OfficeOut])
async def list_offices(_: dict = Depends(current_user), session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(offices))
    return [dict(row._mapping) for row in result.fetchall()]

@router.post("", response_model=OfficeOut, status_code=201)
async def create_office(payload: OfficeIn, _: dict = Depends(current_user), session: AsyncSession = Depends(get_session)):
    vals = payload.dict()
    result = await session.execute(insert(offices).values(**vals).returning(offices))
    await session.commit()
    row = result.fetchone()
    return dict(row._mapping)

@router.put("/{office_id}", response_model=OfficeOut)
async def update_office(office_id: int, payload: OfficeIn, _: dict = Depends(current_user), session: AsyncSession = Depends(get_session)):
    stmt = update(offices).where(offices.c.id == office_id).values(**payload.dict()).returning(offices)
    result = await session.execute(stmt)
    if not result.rowcount:
        raise HTTPException(status_code=404, detail="Office not found")
    await session.commit()
    row = result.fetchone()
    return dict(row._mapping)

@router.delete("/{office_id}", status_code=204)
async def delete_office(office_id: int, _: dict = Depends(current_user), session: AsyncSession = Depends(get_session)):
    result = await session.execute(delete(offices).where(offices.c.id == office_id))
    if not result.rowcount:
        raise HTTPException(status_code=404, detail="Office not found")
    await session.commit()

@router.post("/{office_id}/generate-slots", response_model=GenerateSlotsOut)
async def generate_slots(
    office_id: int, 
    payload: GenerateSlotsIn, 
    _: dict = Depends(current_user), 
    session: AsyncSession = Depends(get_session)
):
    office_result = await session.execute(select(offices).where(offices.c.id == office_id))
    office = office_result.fetchone()
    if not office:
        raise HTTPException(status_code=404, detail="Office not found")
    
    date = datetime.fromisoformat(payload.date).date()
    open_dt = datetime.combine(date, datetime.strptime(str(office.open_time), "%H:%M:%S").time())
    close_dt = datetime.combine(date, datetime.strptime(str(office.close_time), "%H:%M:%S").time())
    
    delta = timedelta(minutes=office.slot_duration_minutes)
    cursor = open_dt
    generated = 0
    slot_rows = []
    
    while cursor + delta <= close_dt:
        slot_rows.append({
            "office_id": office_id,
            "date": date,
            "start_time": cursor.time().strftime("%H:%M:%S"),
            "end_time": (cursor + delta).time().strftime("%H:%M:%S"),
            "booked": False
        })
        cursor += delta
    
    if slot_rows:
        await session.execute(insert(slots), slot_rows)
        generated = len(slot_rows)
    await session.commit()
    
    return {"generated_count": generated}
