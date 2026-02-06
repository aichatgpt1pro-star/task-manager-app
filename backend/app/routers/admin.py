from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app import models
from app.db import get_db

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/dashboard")
async def dashboard(db: Session = Depends(get_db)):
    donations_total = db.query(func.coalesce(func.sum(models.Donation.amount), 0)).scalar()
    recurring_count = db.query(models.Donation).filter(models.Donation.stripe_subscription_id.isnot(None)).count()
    campaigns = db.query(models.DonationCampaign).count()
    devices = db.query(models.Device).count()
    return {
        "donations_total": float(donations_total or 0),
        "recurring_donors": recurring_count,
        "campaigns": campaigns,
        "devices": devices,
    }
