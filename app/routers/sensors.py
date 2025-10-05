from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Device, Sensor, SensorData
from schemas import SensorDataCreate, SensorDataResponse, SensorCreate, SensorResponse
from middleware import verify_admin_api_key
import uuid

router = APIRouter(prefix="/sensor", tags=["sensor"])

@router.post("/", response_model=SensorDataResponse)
def post_sensor_data(data: SensorDataCreate, api_key: str, db: Session = Depends(get_db)):
    device = db.query(Device).filter(Device.mac_address == data.device_mac).first()
    sensor = db.query(Sensor).filter(Sensor.id == data.sensor_id).first()
    if not device or device.api_key != api_key:
        raise HTTPException(status_code=403, detail="Forbidden")
    if not sensor:
        raise HTTPException(status_code=404, detail="Sensor not found")

    sensor_entry = SensorData(
        id=str(uuid.uuid4()),
        device_mac=data.device_mac,
        sensor_id=data.sensor_id,
        payload=data.payload,
        timestamp=data.timestamp
    )
    db.add(sensor_entry)
    db.commit()
    db.refresh(sensor_entry)
    return sensor_entry

@router.post("/", response_model=SensorResponse, dependencies=[Depends(verify_admin_api_key)])
def create_sensor(sensor: SensorCreate, db: Session = Depends(get_db)):
    device = db.query(Device).filter(Device.mac_address == sensor.device_mac).first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")

    existing = db.query(Sensor).filter(
        Sensor.device_mac == sensor.device_mac,
        Sensor.number == sensor.number
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Sensor with this number already exists for this device")

    new_sensor = Sensor(number=sensor.number, name=sensor.name, device_mac=sensor.device_mac)
    db.add(new_sensor)
    db.commit()
    db.refresh(new_sensor)
    return new_sensor

@router.get("/", response_model=list[SensorDataResponse])
def get_all_data(db: Session = Depends(get_db)):
    return db.query(SensorData).order_by(SensorData.timestamp.desc()).all()

@router.get("/{device_mac}", response_model=list[SensorDataResponse])
def get_device_data(device_mac: str, db: Session = Depends(get_db)):
    return db.query(SensorData).filter(SensorData.device_mac == device_mac).order_by(SensorData.timestamp.desc()).all()

@router.delete("/{sensor_id}", dependencies=[Depends(verify_admin_api_key)])
def delete_sensor(sensor_id: int, db: Session = Depends(get_db)):
    sensor = db.query(Sensor).filter(Sensor.id == sensor_id).first()
    if not sensor:
        raise HTTPException(status_code=404, detail="Sensor not found")
    db.delete(sensor)
    db.commit()
    return {"detail": f"Sensor {sensor_id} deleted successfully"}