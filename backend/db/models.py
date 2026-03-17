from datetime import datetime
from sqlalchemy import Date, Time, Boolean, CheckConstraint, Column, Integer, String, ForeignKey, text
from backend.core.config import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    username = Column(String(32), unique=True, nullable=False)
    email = Column(String(254), unique=True, nullable=False)
    password_hash = Column(String(60), nullable=False)
    created_at = Column(
        text("TIMESTAMPTZ"),
        server_default=text("NOW()"),
        nullable=False
    )

class Slot(Base):
    __tablename__ = "slots"
    
    id = Column(Integer, primary_key=True)
    office_id = Column(Integer, nullable=False)
    date = Column(Date, nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    booked = Column(Boolean, default=False)
    booked_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    
    __table_args__ = (
        CheckConstraint("start_time < end_time", name="slot_overlap"),
    )
