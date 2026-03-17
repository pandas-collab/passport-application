from sqlalchemy import Boolean, Column, Date, ForeignKey, Integer, String, Text, Time, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    email = Column(String(100), unique=True, index=True)
    password_hash = Column(String(255))
    
    bookings = relationship("Booking", back_populates="user")

class Slot(Base):
    __tablename__ = "slots"
    
    id = Column(Integer, primary_key=True, index=True)
    office_id = Column(Integer, nullable=False)
    date = Column(Date, nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    booked = Column(Boolean, default=False)
    
    bookings = relationship("Booking", back_populates="slot")

class Booking(Base):
    __tablename__ = "bookings"
    
    id = Column(Integer, primary_key=True, index=True)
    slot_id = Column(Integer, ForeignKey("slots.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    booking_time = Column(DateTime, nullable=False)
    status = Column(String(20), default="pending")  # pending, confirmed, cancelled
    
    slot = relationship("Slot", back_populates="bookings")
    user = relationship("User", back_populates="bookings")
