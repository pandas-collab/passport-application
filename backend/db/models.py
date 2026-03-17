from sqlalchemy import Column, Integer, String, Date, Time, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)

class Office(Base):
    __tablename__ = "offices"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    address = Column(String)
    contact = Column(String)

class Slot(Base):
    __tablename__ = "slots"
    id = Column(Integer, primary_key=True, index=True)
    office_id = Column(Integer, ForeignKey("offices.id"))
    date = Column(Date)
    start_time = Column(Time)
    end_time = Column(Time)
    booked = Column(Boolean, default=False)
    office = relationship("Office")

class Office(Base):
    __tablename__ = 'offices'
    id          = Column(Integer, primary_key=True)
    name        = Column(String, nullable=False)
    address     = Column(String, nullable=False)
