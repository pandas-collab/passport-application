from sqlalchemy import (
    Column, Integer, String, Date, Time, Boolean, ForeignKey, UniqueConstraint, CheckConstraint
)
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func
from sqlalchemy.types import DateTime, Text

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id: int = Column(Integer, primary_key=True)
    username: str = Column(String(32), unique=True, nullable=False)
    email: str = Column(String(254), unique=True, nullable=False)
    password_hash: str = Column(String(60), nullable=False)
    created_at = Column(DateTime, server_default=func.now())


class Slot(Base):
    __tablename__ = 'slots'
    id: int = Column(Integer, primary_key=True)
    office_id: int = Column(Integer, nullable=False)
    date: Date = Column(Date, nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    booked: bool = Column(Boolean, default=False)
    booked_by = Column(Integer, ForeignKey('users.id'), nullable=True)

    __table_args__ = (CheckConstraint('start_time < end_time', name='slot_overlap'),)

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
        CheckConstraint("start_time < end_time", name="slot_overlap_check"),
        UniqueConstraint("office_id", "date", "start_time", "end_time"),
    )
