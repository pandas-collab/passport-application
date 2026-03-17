from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import date
from pydantic import BaseModel
from typing import List, Optional
from backend.db.session import get_db
from backend.services.office_service import OfficeService
from backend.db.models import Office

router = APIRouter(prefix="/api", tags=["offices"])


class CreateOfficeRequest(BaseModel):
    name: str
    address: str


class UpdateOfficeRequest(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None


class GenerateSlotsRequest(BaseModel):
    office_id: int
    start_date: date
    durations_minutes: List[int]


@router.post("/offices", response_model=dict)
async def create_office(
    body: CreateOfficeRequest,
    session: AsyncSession = Depends(get_db)
):
    office = await OfficeService.create_office(session, body.name, body.address)
    return {"id": office.id, "name": office.name, "address": office.address}


@router.put("/offices/{office_id}", response_model=dict)
async def update_office(
    office_id: int,
    body: UpdateOfficeRequest,
    session: AsyncSession = Depends(get_db)
):
    office = await OfficeService.update_office(
        session, office_id, body.name, body.address
    )
    return {"id": office.id, "name": office.name, "address": office.address}


@router.delete("/offices/{office_id}")
async def delete_office(
    office_id: int,
    session: AsyncSession = Depends(get_db)
):
    await OfficeService.delete_office(session, office_id)
    return {"ok": True}


@router.post("/generate-slots", response_model=dict)
async def generate_slots(
    body: GenerateSlotsRequest,
    session: AsyncSession = Depends(get_db)
):
    ids = await OfficeService.generate_slots(
        session,
        body.office_id,
        body.start_date,
        body.durations_minutes
    )
    return {"slot_ids": ids}
