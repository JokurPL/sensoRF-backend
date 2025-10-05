from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Device, Sensor
from schemas import DeviceCreate, DeviceResponse
from middleware import verify_admin_api_key
import secrets

router = APIRouter(prefix="/device", tags=["device"])

@router.post("/", response_model=DeviceResponse)
def create_device(device: DeviceCreate, db: Session = Depends(get_db)):
    existing = db.query(Device).filter(Device.mac_address == device.mac_address).first()
    if existing:
        raise HTTPException(status_code=400, detail="Device with this MAC already exists")

    api_key = secrets.token_hex(4)
    new_device = Device(mac_address=device.mac_address, name=device.name, api_key=api_key)
    db.add(new_device)
    db.commit()
    db.refresh(new_device)
    
    for i in range(1, 7):
        sensor = Sensor(number=i, name=f"Sensor {i}", device_mac=new_device.mac_address)
        db.add(sensor)
    db.commit()
    
    return new_device

@router.get("/", response_model=list[DeviceResponse], dependencies=[Depends(verify_admin_api_key)])
def get_all_devices(db: Session = Depends(get_db)):
    return db.query(Device).all()

@router.delete("/{mac_address}", dependencies=[Depends(verify_admin_api_key)])
def delete_device(mac_address: str, db: Session = Depends(get_db)):
    device = db.query(Device).filter(Device.mac_address == mac_address).first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    db.delete(device)
    db.commit()
    return {"detail": f"Device {mac_address} deleted successfully"}