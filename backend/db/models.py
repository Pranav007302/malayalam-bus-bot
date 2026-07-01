from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from .database import Base

class BusSchedule(Base):
    __tablename__ = "bus_schedule"

    id            = Column(Integer, primary_key=True, autoincrement=True)
    bus_id        = Column(String(20), unique=True, nullable=False)
    bus_number    = Column(String(20))
    source        = Column(String(100), nullable=False)
    source_ml     = Column(String(100))
    destination   = Column(String(100), nullable=False)
    destination_ml = Column(String(100))
    departure_time = Column(String(10))
    arrival_time   = Column(String(10))
    duration_mins  = Column(Integer)
    bus_type       = Column(String(50))
    fare           = Column(Float)
    seats_total    = Column(Integer)
    seats_available = Column(Integer)
    stops          = Column(String(500))

class Booking(Base):
    __tablename__ = "bookings"

    id             = Column(Integer, primary_key=True, autoincrement=True)
    bus_id         = Column(String(20), nullable=False)
    passenger_name = Column(String(100))
    seats_booked   = Column(Integer, default=1)
    token_number   = Column(String(20), unique=True)
    booked_at      = Column(DateTime, server_default=func.now())
    status         = Column(String(20), default="confirmed")
