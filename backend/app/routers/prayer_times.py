import uuid
from datetime import date
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas
from app.db import get_db
from app.services.prayer_times import compute_for_date

router = APIRouter(prefix="/prayer-times", tags=["prayer-times"])


@router.get("/{mosque_id}/today", response_model=schemas.PrayerTimeResponse)
async def get_today(mosque_id: str, db: Session = Depends(get_db)):
    today = date.today()
    record = (
        db.query(models.PrayerTime)
        .filter(models.PrayerTime.mosque_id == mosque_id, models.PrayerTime.date == today)
        .first()
    )
    if record:
        return record
    computed = compute_for_date(today)
    record = models.PrayerTime(
        id=str(uuid.uuid4()),
        tenant_id="default",
        mosque_id=mosque_id,
        date=today,
        athan_times=computed["athan_times"],
        iqamah_times=computed["iqamah_times"],
        meta=computed["meta"],
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.post("/{mosque_id}/settings")
async def update_settings(
    mosque_id: str, payload: schemas.PrayerSettingsUpdate, db: Session = Depends(get_db)
):
    settings = (
        db.query(models.PrayerSettings).filter(models.PrayerSettings.mosque_id == mosque_id).first()
    )
    if not settings:
        settings = models.PrayerSettings(id=str(uuid.uuid4()), tenant_id="default", mosque_id=mosque_id)
        db.add(settings)
    for key, value in payload.dict().items():
        setattr(settings, key, value)
    db.commit()
    return {"status": "updated"}


@router.post("/{mosque_id}/timetable")
async def upload_timetable(mosque_id: str, db: Session = Depends(get_db)):
    if not mosque_id:
        raise HTTPException(status_code=400, detail="mosque_id required")
    return {"status": "accepted", "mosque_id": mosque_id}
