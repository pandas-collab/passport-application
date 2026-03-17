from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel, Field
from datetime import datetime, timedelta, date, time
from typing import List
import sqlalchemy as sa

from backend.db.session import get_db
from backend.core.security import get_current_user
from backend.db.models import Office, Slot, User

router = APIRouter(prefix="/api/offices", tags=["offices"])


class OfficeCreate(BaseModel):
    office_name: str = Field(..., min_length=1, max_length=100)
    office_address: str = Field(..., min_length=1, max_length=255)
    phone: str = Field(..., min_length=1, max_length=50)


class OfficeUpdate(BaseModel):
    office_name: str = Field(..., min_length=1, max_length=100)
    office_address: str = Field(..., min_length=1, max_length=255)
    phone: str = Field(..., min_length=1, max_length=50)


class OfficeOut(BaseModel):
    id: int
    office_name: str
    office_address: str
    phone: str


class SlotGenerateIn(BaseModel):
    date: date
    start_time: time
    end_time: time
    slot_duration_mins: int = Field(..., gt=0)


@router.get("", response_model=List[OfficeOut])
async def list_offices(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get all offices"""
    result = await db.execute(sa.select(Office))
    offices = result.scalars().all()
    return [OfficeOut.model_validate(office) for office in offices]


@router.post("", response_model=OfficeOut, status_code=status.HTTP_201_CREATED)
async def create_office(
    office: OfficeCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Create a new office"""
    new_office = Office(
        office_name=office.office_name,
        office_address=office.office_address,
        phone=office.phone,
    )
    db.add(new_office)
    await db.commit()
    await db.refresh(new_office)
    return OfficeOut.model_validate(new_office)


@router.put("/{office_id}", response_model=OfficeOut)
async def update_office(
    office_id: int,
    office: OfficeUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Update an existing office"""
    result = await db.execute(sa.select(Office).where(Office.id == office_id))
    db_office = result.scalar_one_or_none()
    
    if not db_office:
        raise HTTPException(status_code=404, detail="Office not found")
    
    db_office.office_name = office.office_name
    db_office.office_address = office.office_address
    db_office.phone = office.phone
    
    await db.commit()
    await db.refresh(db_office)
    return OfficeOut.model_validate(db_office)


@router.delete("/{office_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_office(
    office_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Delete an office"""
    result = await db.execute(sa.select(Office).where(Office.id == office_id))
    office = result.scalar_one_or_none()
    
    if not office:
        raise HTTPException(status_code=404, detail="Office not found")
    
    await db.delete(office)
    await db.commit()


@router.post("/{office_id}/generate-slots", status_code=status.HTTP_201_CREATED)
async def generate_slots(
    office_id: int,
    params: SlotGenerateIn,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Generate time slots for an office"""
    # Verify office exists
    result = await db.execute(sa.select(Office).where(Office.id == office_id))
    office = result.scalar_one_or_none()
    
    if not office:
        raise HTTPException(status_code=404, detail="Office not found")
    
    # Convert times to minutes for easier calculation
    start_minutes = params.start_time.hour * 60 + params.start_time.minute
    end_minutes = params.end_time.hour * 60 + params.end_time.minute
    
    if start_minutes >= end_minutes:
        raise HTTPException(status_code=400, detail="end_time must be after start_time")
    
    # Generate slots
    slots_to_create = []
    current = start_minutes
    
    while current + params.slot_duration_mins <= end_minutes:
        slot_start = time(hour=current // 60, minute=current % 60)
        slot_end = time(hour=(current + params.slot_duration_mins) // 60, 
                       minute=(current + params.slot_duration_mins) % 60)
        
        slots_to_create.append({
            'office_id': office_id,
            'date': params.date,
            'start_time': slot_start,
            'end_time': slot_end,
            'booked': False,
        })
        
        current += params.slot_duration_mins
    
    # Insert all slots in bulk
    if slots_to_create:
        result = await db.execute(sa.insert(Slot).returning(Slot.id), slots_to_create)
        slot_ids = result.scalars().all()
        await db.commit()
        
    return {"generated": len(slots_to_create)}
