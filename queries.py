from sqlalchemy import create_engine, func
from sqlalchemy.orm import Session

from models import Reading, Alert, Device, Trip

engine = create_engine("sqlite:///coldchain.db")

with Session(engine) as session:

    max_temp = session.query(
        func.max(Reading.temp_dht)
    ).scalar()

    total_alerts = session.query(
        func.count(Alert.id)
    ).scalar()

    total_devices = session.query(
        func.count(Device.device_id)
    ).scalar()

    total_trips = session.query(
        func.count(Trip.id)
    ).scalar()

    print(f"Highest temperature: {max_temp}°C")
    print(f"Total alerts: {total_alerts}")
    print(f"Total devices: {total_devices}")
    print(f"Total trips: {total_trips}")
