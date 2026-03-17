from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional

class AppointmentBase(BaseModel):
    date: date
    time_slot: str
    client_name: str
    client_email: EmailStr
    client_phone: Optional[str] = None
    service_type: str = "Consultation"
    duration_minutes: int = 60

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentResponse(AppointmentBase):
    id: int
    is_booked: bool
    
    class Config:
        from_attributes = True
