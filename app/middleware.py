from fastapi import Header, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Device
import os

ADMIN_API_KEY = os.getenv("ADMIN_API_KEY", "supersecret")

def verify_device_api_key(x_api_key: str = Header(...), db: Session = Depends(get_db)) -> Device:
    device = db.query(Device).filter(Device.api_key == x_api_key).first()
    if not device:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return device

def verify_admin_api_key(x_api_key: str = Header(...)):
    if x_api_key != ADMIN_API_KEY:
        raise HTTPException(status_code=403, detail="Not authorized")
    return True
