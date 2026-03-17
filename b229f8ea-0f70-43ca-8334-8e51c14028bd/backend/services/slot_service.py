from typing import List, Optional
from sqlalchemy import select, and_, func
from sqlalchemy.ext.asyncio import AsyncSession

from backend.db.models import Slot, Booking, User
from backend.core.security import get_current_user
import uuid


async def get_slots_by_date(session: AsyncSession, date: str, office_id: Optional[int] = None) -> List[dict]:
    """Retrieve available slots for a given date and optional office_id."""
    
    query = select(Slot).where(Slot.date == date)
    
    if office_id is not None:
        query = query.where(Slot.office_id == office_id)
    
    query = query.order_by(Slot.start_time)
    
    result = await session.execute(query)
    slots = result.scalars().all()
    
    return [
        {
            "id": slot.id,
            "office_id": slot.office_id,
            "date": str(slot.date),
            "start_time": slot.start_time.strftime("%H:%M:%S"),
            "end_time": slot.end_time.strftime("%H:%M:%S"),
            "booked": slot.booked
        }
        for slot in slots
    ]


async def book_slot_for_user(session: AsyncSession, slot_id: int, user_id: int) -> dict:
    """Book a slot for a user."""
    
    # Get the slot
    slot = await session.get(Slot, slot_id)
    if not slot:
        raise ValueError("Slot not found")
    
    if slot.booked:
        raise ValueError("Slot already booked")
    
    # Update slot
    slot.booked = True
    slot.booked_by = user_id
    
    # Create booking record
    booking = Booking(
        slot_id=slot_id,
        user_id=user_id,
        reference=str(uuid.uuid4())[:8].upper()
    )
    session.add(booking)
    
    await session.commit()
    await session.refresh(booking)
    
    return {
        "booking_id": booking.id,
        "slot_id": slot_id,
        "confirmed_at": booking.booked_at.isoformat()
    }


async def cancel_slot(session: AsyncSession, slot_id: int, user_id: int) -> dict:
    """Cancel a booking (for admin or booking owner)."""
    
    slot = await session.get(Slot, slot_id)
    if not slot:
        raise ValueError("Slot not found")
    
    if not slot.booked:
        raise ValueError("Slot not booked")
    
    if slot.booked_by != user_id:
        raise ValueError("Not authorized to cancel this slot")
    
    # Get booking
    query = select(Booking).where(
        and_(Booking.slot_id == slot_id, Booking.user_id == user_id)
    )
    result = await session.execute(query)
    booking = result.scalar_one_or_none()
    
    if booking:
        await session.delete(booking)
    
    slot.booked = False
    slot.booked_by = None
    
    await session.commit()
    
    return {"status": "cancelled", "slot_id": slot_id}


async def get_user_bookings(session: AsyncSession, user_id: int) -> List[dict]:
    """Get all bookings for a user."""
    
    query = select(Booking, Slot).join(Slot, Booking.slot_id == Slot.id).where(Booking.user_id == user_id)
    query = query.order_by(Booking.booked_at.desc())
    
    result = await session.execute(query)
    bookings = result.fetchall()
    
    return [
        {
            "booking_id": booking.id,
            "reference": booking.reference,
            "slot": {
                "id": slot.id,
                "office_id": slot.office_id,
                "date": str(slot.date),
                "start_time": slot.start_time.strftime("%H:%M:%S"),
                "end_time": slot.end_time.strftime("%H:%M:%S")
            },
            "booked_at": booking.booked_at.isoformat()
        }
        for booking, slot in bookings
    ]
