from sqlalchemy import Column, Integer, String, DateTime, Boolean, Date, Time, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    bookings = relationship("Slot", back_populates="user")

class Slot(Base):
    __tablename__ = "slots"
    
    id = Column(Integer, primary_key=True)
    office_id = Column(Integer, index=True)
    date = Column(Date, index=True)
    start_time = Column(Time)
    end_time = Column(Time)
    booked = Column(Boolean, default=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    user = relationship("User", back_populates="bookings")
