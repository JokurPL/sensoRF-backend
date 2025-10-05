from pydantic import BaseModel
from datetime import datetime

class SensorDataBase(BaseModel):
    payload: float
    timestamp: datetime
    sensor_id: int
    device_mac: str

class SensorDataCreate(SensorDataBase):
    pass

class SensorDataResponse(SensorDataBase):
    id: str

    class Config:
        orm_mode = True
    
class SensorCreate(BaseModel):
    number: int
    name: str | None = None
    device_mac: str
    
class SensorResponse(BaseModel):
    id: int
    number: int
    name: str | None
    device_mac: str

    class Config:
        orm_mode = True

#########################
###### DEVICE ###########
#########################

class DeviceCreate(BaseModel):
    mac_address: str
    name: str

class DeviceResponse(BaseModel):
    mac_address: str
    name: str
    api_key: str

    class Config:
        orm_mode = True