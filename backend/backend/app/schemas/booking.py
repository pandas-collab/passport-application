from pydantic import BaseModel
from datetime import datetime

class BookRequest(BaseModel):
    slot_id: int
    user_email: str

class BookResponse(BaseModel):
    booking_id: int
    slot_id: int
    confirmed_at: datetime
