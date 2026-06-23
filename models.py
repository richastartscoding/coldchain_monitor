from sqlalchemy import Column, Integer, String, Float, DateTime, create_engine
from sqlalchemy.orm import declarative_base
from datetime import datetime
Base = declarative_base()

class Reading(Base):
    __tablename__ = "readings"

    id = Column(Integer, primary_key=True)
    device_id = Column(String)
    temp_dht = Column(Float)
    temp_ds = Column(Float)
    humidity = Column(Float)
    battery_v = Column(Float)
    server_ts = Column(DateTime, default=datetime.utcnow)
class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True)
    device_id = Column(String)
    alert_type = Column(String)
    value = Column(Float)
    triggered_at = Column(DateTime, default=datetime.utcnow)
    resolved_at = Column(DateTime, nullable=True)
class Device(Base):
    __tablename__ = "devices"

    device_id = Column(String, primary_key=True)
    name = Column(String)
    location = Column(String)
    registered_at = Column(DateTime, default=datetime.utcnow)
    alert_chat_id = Column(String)

class Trip(Base):
    __tablename__ = "trips"

    id = Column(Integer, primary_key=True)
    device_id = Column(String)
    started_at = Column(DateTime)
    ended_at = Column(DateTime, nullable=True)
    route_name = Column(String)
    status = Column(String)


engine = create_engine("sqlite:///coldchain.db")

Base.metadata.create_all(engine)

print("Database created successfully!")
