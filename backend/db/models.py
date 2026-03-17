from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from backend.db.session import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class Slot(Base):
    __tablename__ = "slots"
    
    id = Column(Integer, primary_key=True, index=True)
    office_id = Column(Integer, index=True)
    date = Column(String(10), index=True)
    start_time = Column(String(5))
    end_time = Column(String(5))
    booked = Column(Integer, default=0)
