import uuid
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from app.db import get_db
from app.services.donations import create_payment_intent, create_subscription

router = APIRouter(prefix="/donations", tags=["donations"])


@router.post("/campaigns", response_model=schemas.DonationCampaignResponse)
async def create_campaign(payload: schemas.DonationCampaignCreate, db: Session = Depends(get_db)):
    campaign = models.DonationCampaign(id=str(uuid.uuid4()), tenant_id="default", **payload.dict())
    db.add(campaign)
    db.commit()
    db.refresh(campaign)
    return campaign


@router.post("", response_model=schemas.DonationResponse)
async def create_donation(payload: schemas.DonationCreate, db: Session = Depends(get_db)):
    payment_intent = create_payment_intent(payload.amount, payload.currency)
    subscription_id = None
    if payload.recurring:
        subscription_id = create_subscription(payload.amount, payload.currency)
    donation = models.Donation(
        id=str(uuid.uuid4()),
        tenant_id="default",
        mosque_id=payload.mosque_id,
        campaign_id=payload.campaign_id,
        amount=payload.amount,
        currency=payload.currency,
        status="requires_payment",
        stripe_payment_intent_id=payment_intent,
        stripe_subscription_id=subscription_id,
    )
    db.add(donation)
    db.commit()
    db.refresh(donation)
    return donation


@router.post("/webhooks/stripe")
async def stripe_webhook():
    return {"status": "received"}
