from fastapi import FastAPI
from database import Base, engine
from routers import sensors, device

Base.metadata.create_all(bind=engine)

app = FastAPI(title="sensoRF API")

app.include_router(sensors.router)
app.include_router(device.router)  
