from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String(32), unique=True, nullable=False)
    email = Column(String(254), unique=True, nullable=False)
    password_hash = Column(String(60), nullable=False)
    created_at = Column(DateTime, server_default=func.now())

# ---- future_SLOT placeholders (DO NOT REMOVE) ----
class Slot(Base):
    __tablename__ = "slots"
    id = Column(Integer, primary_key=True)
    office_id = Column(Integer, nullable=False)
    date = Column(String, nullable=False)
    start_time = Column(String, nullable=False)
    end_time = Column(String, nullable=False)
    booked = Column(String, default=False)
    booked_by = Column(Integer, nullable=True)
