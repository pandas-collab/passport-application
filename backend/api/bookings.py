from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from core.middleware import get_current_user
from db.session import get_db
from services.slot_service import SlotService
from pydantic import BaseModel

router = APIRouter(tags=["bookings"])

class BookSlotPayload(BaseModel):
    slot_id: int

@router.post("/api/book-slot", response_model=dict)
async def book_slot(
    payload: BookSlotPayload,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    booking_id = await SlotService.book_slot(db, payload.slot_id, user["id"])
    if not booking_id:
        raise HTTPException(status_code=409, detail="Slot unavailable or not found")
    from services.email_service import EmailService
    from db.models import Slot
    slot_obj = await db.get(Slot, booking_id)
    slot = {
        "office_id": slot_obj.office_id,
        "date": str(slot_obj.date),
        "start_time": slot_obj.start_time.isoformat(),
        "end_time": slot_obj.end_time.isoformat()
    }
    await EmailService.send_booking_confirmation(user["email"], slot)
    return {
        "booking_id": booking_id,
        "slot_id": payload.slot_id,
        "confirmed_at": datetime.datetime.utcnow().isoformat()
    }
