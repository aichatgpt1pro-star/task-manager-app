import uuid
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from app.db import get_db

router = APIRouter(prefix="/content", tags=["content"])


@router.post("/announcements", response_model=schemas.AnnouncementResponse)
async def create_announcement(payload: schemas.AnnouncementCreate, db: Session = Depends(get_db)):
    announcement = models.Announcement(
        id=str(uuid.uuid4()),
        tenant_id="default",
        mosque_id=payload.mosque_id,
        title=payload.title,
        body=payload.body,
        publish_at=payload.publish_at,
    )
    db.add(announcement)
    db.commit()
    db.refresh(announcement)
    return announcement


@router.get("/announcements", response_model=list[schemas.AnnouncementResponse])
async def list_announcements(db: Session = Depends(get_db)):
    return db.query(models.Announcement).all()


@router.post("/events", response_model=schemas.EventResponse)
async def create_event(payload: schemas.EventCreate, db: Session = Depends(get_db)):
    event = models.Event(
        id=str(uuid.uuid4()),
        tenant_id="default",
        mosque_id=payload.mosque_id,
        title=payload.title,
        description=payload.description,
        starts_at=payload.starts_at,
        ends_at=payload.ends_at,
        location=payload.location,
        capacity=payload.capacity,
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


@router.get("/events", response_model=list[schemas.EventResponse])
async def list_events(db: Session = Depends(get_db)):
    return db.query(models.Event).all()
