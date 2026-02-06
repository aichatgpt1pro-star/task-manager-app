from datetime import date, datetime
from typing import Dict, List, Optional
from pydantic import BaseModel, EmailStr


class MosqueBase(BaseModel):
    name: str
    address: str
    city: str
    country: str
    timezone: str
    geo_lat: float
    geo_lng: float
    languages: List[str]
    branding: Dict
    contact: Dict


class MosqueCreate(MosqueBase):
    tenant_id: str


class MosqueResponse(MosqueBase):
    id: str
    tenant_id: str
    created_at: datetime

    class Config:
        orm_mode = True


class PrayerSettingsUpdate(BaseModel):
    mode: str
    method: str
    madhab: str
    high_latitude_rule: str
    offsets: Dict[str, int]


class PrayerTimeResponse(BaseModel):
    date: date
    athan_times: Dict[str, str]
    iqamah_times: Dict[str, str]
    meta: Dict

    class Config:
        orm_mode = True


class AnnouncementCreate(BaseModel):
    mosque_id: str
    title: str
    body: str
    publish_at: Optional[datetime]


class AnnouncementResponse(BaseModel):
    id: str
    mosque_id: str
    title: str
    body: str
    status: str
    publish_at: Optional[datetime]
    created_at: datetime

    class Config:
        orm_mode = True


class EventCreate(BaseModel):
    mosque_id: str
    title: str
    description: str
    starts_at: datetime
    ends_at: datetime
    location: str
    capacity: Optional[int]


class EventResponse(BaseModel):
    id: str
    mosque_id: str
    title: str
    description: str
    starts_at: datetime
    ends_at: datetime
    location: str
    capacity: Optional[int]
    created_at: datetime

    class Config:
        orm_mode = True


class DonationCampaignCreate(BaseModel):
    mosque_id: str
    name: str
    category: str
    goal_amount: float
    currency: str
    description: str


class DonationCampaignResponse(BaseModel):
    id: str
    mosque_id: str
    name: str
    category: str
    goal_amount: float
    currency: str
    description: str
    active: bool

    class Config:
        orm_mode = True


class DonationCreate(BaseModel):
    mosque_id: str
    campaign_id: str
    amount: float
    currency: str
    payment_method_id: Optional[str]
    recurring: Optional[bool] = False


class DonationResponse(BaseModel):
    id: str
    status: str
    stripe_payment_intent_id: Optional[str]
    stripe_subscription_id: Optional[str]
    amount: float
    currency: str

    class Config:
        orm_mode = True


class DevicePairRequest(BaseModel):
    mosque_id: str
    device_code: str
    name: Optional[str]


class DeviceStatusResponse(BaseModel):
    id: str
    device_code: str
    status: str
    last_seen: Optional[datetime]
    meta: Dict

    class Config:
        orm_mode = True


class AuthRequest(BaseModel):
    email: Optional[EmailStr]
    phone: Optional[str]


class AuthVerifyRequest(BaseModel):
    email: Optional[EmailStr]
    phone: Optional[str]
    otp: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
