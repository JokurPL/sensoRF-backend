from sqlalchemy import Column, String, Float, DateTime, Integer, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime
import uuid

class Device(Base):
    __tablename__ = "devices"
    mac_address = Column(String, primary_key=True, index=True)
    name = Column(String)
    api_key = Column(String, unique=True)
    sensor_data = relationship("SensorData", back_populates="device")

class Sensor(Base):
    __tablename__ = "sensors"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=True)
    number = Column(Integer)
    sensor_data = relationship("SensorData", back_populates="sensor")

class SensorData(Base):
    __tablename__ = "sensor_data"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    device_mac = Column(String, ForeignKey("devices.mac_address"))
    sensor_id = Column(Integer, ForeignKey("sensors.id"))
    payload = Column(Float)
    timestamp = Column(DateTime, default=datetime.now())

    device = relationship("Device", back_populates="sensor_data")
    sensor = relationship("Sensor", back_populates="sensor_data")
