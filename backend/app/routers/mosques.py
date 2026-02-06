import uuid
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from app.db import get_db

router = APIRouter(prefix="/mosques", tags=["mosques"])


@router.post("", response_model=schemas.MosqueResponse)
async def create_mosque(payload: schemas.MosqueCreate, db: Session = Depends(get_db)):
    mosque = models.Mosque(id=str(uuid.uuid4()), **payload.dict())
    db.add(mosque)
    db.commit()
    db.refresh(mosque)
    return mosque


@router.get("", response_model=list[schemas.MosqueResponse])
async def list_mosques(db: Session = Depends(get_db)):
    return db.query(models.Mosque).all()
