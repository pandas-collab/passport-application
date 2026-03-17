from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from uuid import UUID

class BookingConfirmation(BaseModel):
    booking_id: UUID
    confirmation_token: str
    
    class Config:
        orm_mode = True

class BookingResponse(BaseModel):
    booking_id: UUID
    slot_details: dict  # Only safe fields
    status: str
    
    class Config:
        orm_mode = True

class ErrorResponse(BaseModel):
    error: str
    message: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        orm_mode = True
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
