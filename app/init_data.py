from database import SessionLocal, engine, Base
from models import Device, Sensor

# Tworzenie tabel (jeśli jeszcze nie istnieją)
Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Przykładowe ESP32
devices = [
    Device(mac_address="AA:BB:CC:DD:EE:01", name="ESP32 Lab1", api_key="APIKEY1"),
    Device(mac_address="AA:BB:CC:DD:EE:02", name="ESP32 Lab2", api_key="APIKEY2"),
]

# Przykładowe czujniki
sensors = [
    Sensor(id=1, name="Temperature", number=1),
    Sensor(id=2, name="Humidity", number=2),
    Sensor(id=3, name="Pressure", number=3),
    Sensor(id=4, name="Light", number=4),
    Sensor(id=5, name="CO2", number=5),
    Sensor(id=6, name="VOC", number=6),
]

# Dodawanie do bazy
for d in devices:
    if not db.query(Device).filter(Device.mac_address == d.mac_address).first():
        db.add(d)

for s in sensors:
    if not db.query(Sensor).filter(Sensor.id == s.id).first():
        db.add(s)

db.commit()
db.close()

print("Przykładowe Devices i Sensors dodane do bazy.")
