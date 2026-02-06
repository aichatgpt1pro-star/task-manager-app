from datetime import datetime, date
from sqlalchemy import (
    Boolean,
    Column,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    JSON,
    Numeric,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import relationship
from app.db import Base


class Tenant(Base):
    __tablename__ = "tenants"

    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    plan = Column(String, nullable=False, default="starter")
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True)
    tenant_id = Column(String, ForeignKey("tenants.id"), nullable=False)
    email = Column(String, nullable=True, index=True)
    phone = Column(String, nullable=True, index=True)
    full_name = Column(String, nullable=False)
    role = Column(String, nullable=False, default="worshipper")
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    tenant = relationship("Tenant")


class Mosque(Base):
    __tablename__ = "mosques"

    id = Column(String, primary_key=True)
    tenant_id = Column(String, ForeignKey("tenants.id"), nullable=False)
    name = Column(String, nullable=False)
    address = Column(String, nullable=False)
    city = Column(String, nullable=False)
    country = Column(String, nullable=False)
    timezone = Column(String, nullable=False)
    geo_lat = Column(Float, nullable=False)
    geo_lng = Column(Float, nullable=False)
    languages = Column(JSON, nullable=False, default=list)
    branding = Column(JSON, nullable=False, default=dict)
    contact = Column(JSON, nullable=False, default=dict)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    tenant = relationship("Tenant")


class PrayerSettings(Base):
    __tablename__ = "prayer_settings"

    id = Column(String, primary_key=True)
    tenant_id = Column(String, ForeignKey("tenants.id"), nullable=False)
    mosque_id = Column(String, ForeignKey("mosques.id"), nullable=False, index=True)
    mode = Column(String, nullable=False, default="calculation")
    method = Column(String, nullable=False, default="MWL")
    madhab = Column(String, nullable=False, default="shafi")
    high_latitude_rule = Column(String, nullable=False, default="middle_of_the_night")
    offsets = Column(JSON, nullable=False, default=dict)
    updated_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class TimetableVersion(Base):
    __tablename__ = "timetable_versions"

    id = Column(String, primary_key=True)
    tenant_id = Column(String, ForeignKey("tenants.id"), nullable=False)
    mosque_id = Column(String, ForeignKey("mosques.id"), nullable=False)
    effective_from = Column(Date, nullable=False)
    effective_to = Column(Date, nullable=True)
    upload_name = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class PrayerTime(Base):
    __tablename__ = "prayer_times"

    id = Column(String, primary_key=True)
    tenant_id = Column(String, ForeignKey("tenants.id"), nullable=False)
    mosque_id = Column(String, ForeignKey("mosques.id"), nullable=False)
    date = Column(Date, nullable=False)
    athan_times = Column(JSON, nullable=False)
    iqamah_times = Column(JSON, nullable=False)
    meta = Column(JSON, nullable=False, default=dict)

    __table_args__ = (
        UniqueConstraint("mosque_id", "date", name="uq_prayer_times_mosque_date"),
        Index("ix_prayer_times_tenant_date", "tenant_id", "date"),
    )


class Announcement(Base):
    __tablename__ = "announcements"

    id = Column(String, primary_key=True)
    tenant_id = Column(String, ForeignKey("tenants.id"), nullable=False)
    mosque_id = Column(String, ForeignKey("mosques.id"), nullable=False)
    title = Column(String, nullable=False)
    body = Column(Text, nullable=False)
    status = Column(String, nullable=False, default="published")
    publish_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class Event(Base):
    __tablename__ = "events"

    id = Column(String, primary_key=True)
    tenant_id = Column(String, ForeignKey("tenants.id"), nullable=False)
    mosque_id = Column(String, ForeignKey("mosques.id"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    starts_at = Column(DateTime, nullable=False)
    ends_at = Column(DateTime, nullable=False)
    location = Column(String, nullable=False)
    capacity = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class DonationCampaign(Base):
    __tablename__ = "donation_campaigns"

    id = Column(String, primary_key=True)
    tenant_id = Column(String, ForeignKey("tenants.id"), nullable=False)
    mosque_id = Column(String, ForeignKey("mosques.id"), nullable=False)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    goal_amount = Column(Numeric(12, 2), nullable=False)
    currency = Column(String, nullable=False, default="SAR")
    description = Column(Text, nullable=False)
    active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class Donation(Base):
    __tablename__ = "donations"

    id = Column(String, primary_key=True)
    tenant_id = Column(String, ForeignKey("tenants.id"), nullable=False)
    mosque_id = Column(String, ForeignKey("mosques.id"), nullable=False)
    campaign_id = Column(String, ForeignKey("donation_campaigns.id"), nullable=False)
    user_id = Column(String, ForeignKey("users.id"), nullable=True)
    amount = Column(Numeric(12, 2), nullable=False)
    currency = Column(String, nullable=False)
    status = Column(String, nullable=False, default="pending")
    stripe_payment_intent_id = Column(String, nullable=True, index=True)
    stripe_subscription_id = Column(String, nullable=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class Device(Base):
    __tablename__ = "devices"

    id = Column(String, primary_key=True)
    tenant_id = Column(String, ForeignKey("tenants.id"), nullable=False)
    mosque_id = Column(String, ForeignKey("mosques.id"), nullable=True)
    device_code = Column(String, nullable=False, unique=True)
    name = Column(String, nullable=True)
    status = Column(String, nullable=False, default="pending")
    last_seen = Column(DateTime, nullable=True)
    meta = Column(JSON, nullable=False, default=dict)


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(String, primary_key=True)
    tenant_id = Column(String, ForeignKey("tenants.id"), nullable=False)
    actor_id = Column(String, ForeignKey("users.id"), nullable=True)
    action = Column(String, nullable=False)
    resource_type = Column(String, nullable=False)
    resource_id = Column(String, nullable=False)
    meta = Column(JSON, nullable=False, default=dict)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    __table_args__ = (Index("ix_audit_logs_tenant_created", "tenant_id", "created_at"),)
