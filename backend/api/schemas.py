from datetime import date, time, datetime
from pydantic import BaseModel, EmailStr


class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str


class LoginRequest(BaseModel):
    identifier: str
    password: str


class SlotResponse(BaseModel):
    id: int
    office_id: int
    date: date
    start_time: time
    end_time: time
    booked: bool


class BookingRequest(BaseModel):
    slot_id: int


class BookingResponse(BaseModel):
    booking_id: int
    slot_id: int
    confirmed_at: datetime
