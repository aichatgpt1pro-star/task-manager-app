import uuid
from app.db import SessionLocal
from app import models


def run():
    db = SessionLocal()
    tenant = models.Tenant(id=str(uuid.uuid4()), name="Demo Mosque Org", plan="pro")
    mosque = models.Mosque(
        id=str(uuid.uuid4()),
        tenant_id=tenant.id,
        name="Masjid Noor",
        address="123 Main St",
        city="Riyadh",
        country="Saudi Arabia",
        timezone="Asia/Riyadh",
        geo_lat=24.7136,
        geo_lng=46.6753,
        languages=["en", "ar"],
        branding={"primary": "#0f766e", "logo": "https://example.com/logo.png"},
        contact={"phone": "+966500000000", "email": "info@masjidnoor.org"},
    )
    campaign = models.DonationCampaign(
        id=str(uuid.uuid4()),
        tenant_id=tenant.id,
        mosque_id=mosque.id,
        name="Ramadan Food Baskets",
        category="Ramadan",
        goal_amount=50000,
        currency="SAR",
        description="Provide 500 food baskets during Ramadan.",
    )
    db.add_all([tenant, mosque, campaign])
    db.commit()
    db.close()


if __name__ == "__main__":
    run()
