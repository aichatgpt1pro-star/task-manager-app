import uuid
from datetime import datetime
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from app.db import get_db

router = APIRouter(prefix="/devices", tags=["devices"])


@router.post("/pair", response_model=schemas.DeviceStatusResponse)
async def pair_device(payload: schemas.DevicePairRequest, db: Session = Depends(get_db)):
    device = (
        db.query(models.Device).filter(models.Device.device_code == payload.device_code).first()
    )
    if not device:
        device = models.Device(
            id=str(uuid.uuid4()),
            tenant_id="default",
            mosque_id=payload.mosque_id,
            device_code=payload.device_code,
            name=payload.name,
            status="paired",
            last_seen=datetime.utcnow(),
        )
        db.add(device)
    else:
        device.mosque_id = payload.mosque_id
        device.name = payload.name
        device.status = "paired"
        device.last_seen = datetime.utcnow()
    db.commit()
    db.refresh(device)
    return device


@router.post("/heartbeat/{device_code}")
async def heartbeat(device_code: str, db: Session = Depends(get_db)):
    device = (
        db.query(models.Device).filter(models.Device.device_code == device_code).first()
    )
    if device:
        device.last_seen = datetime.utcnow()
        db.commit()
    return {"status": "ok"}
