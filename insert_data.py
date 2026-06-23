from sqlalchemy.orm import Session
from sqlalchemy import create_engine

from models import Reading, Device, Alert, Trip
from datetime import datetime
engine = create_engine("sqlite:///coldchain.db")
with Session(engine) as session:
    device = Device(
        device_id="ESP32-001",
    	name="Truck Sensor",
    	location="Jodhpur",
    	alert_chat_id="123456"
      )

    session.add(device)
    reading = Reading(
    	device_id="ESP32-001",
    	temp_dht=4.2,
    	temp_ds=4.1,
    	humidity=65.0,
    	battery_v=3.8
      )

    session.add(reading)
    alert = Alert(
        device_id="ESP32-001",
        alert_type="TEMP_HIGH",
        value=8.5
    )

    session.add(alert)

    trip = Trip(
        device_id="ESP32-001",
        started_at=datetime.utcnow(),
        route_name="Jodhpur-Barmer",
        status="ACTIVE"
    )

    session.add(trip)

    session.commit()
print("Test data inserted successfully!")
