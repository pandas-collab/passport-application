from pydantic import BaseModel
from datetime import date, time, datetime

class SlotOut(BaseModel):
    id: int
    office_id: int
    date: date
    start_time: time
    end_time: time
    booked: bool

    class Config:
        from_attributes = True

class BookingRequest(BaseModel):
    slot_id: int

class BookingOut(BaseModel):
    booking_id: int
    slot_id: int
    confirmed_at: datetime

    class Config:
        from_attributes = True
