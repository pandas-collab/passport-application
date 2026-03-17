
from sqlalchemy import Column, Integer, Date, Time, Boolean, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship
from .session import Base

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
        CheckConstraint('start_time < end_time', name='slot_overlap'),
    )
