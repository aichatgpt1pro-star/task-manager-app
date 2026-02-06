from fastapi import FastAPI
from app.routers import auth, mosques, prayer_times, donations, content, devices, admin
from app.db import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Masjid Platform API")

app.include_router(auth.router)
app.include_router(mosques.router)
app.include_router(prayer_times.router)
app.include_router(donations.router)
app.include_router(content.router)
app.include_router(devices.router)
app.include_router(admin.router)


@app.get("/health")
async def health():
    return {"status": "ok"}
