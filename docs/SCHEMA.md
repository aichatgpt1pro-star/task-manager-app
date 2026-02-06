# Database Schema

## Core Tables
- **tenants**: id, name, plan, created_at
- **users**: id, tenant_id, email, phone, role, created_at
- **mosques**: id, tenant_id, name, address, city, country, timezone, geo_lat, geo_lng

## Prayer Tables
- **prayer_settings**: mosque_id, mode, method, madhab, offsets
- **timetable_versions**: mosque_id, effective_from, effective_to, upload_name
- **prayer_times**: mosque_id, date, athan_times JSON, iqamah_times JSON (unique per date)

## Content Tables
- **announcements**: mosque_id, title, body, status, publish_at
- **events**: mosque_id, title, starts_at, ends_at, location, capacity

## Donation Tables
- **donation_campaigns**: mosque_id, name, category, goal_amount, currency
- **donations**: mosque_id, campaign_id, amount, currency, stripe_payment_intent_id, stripe_subscription_id, status

## Device Tables
- **devices**: tenant_id, mosque_id, device_code, status, last_seen

## Audit Logs
- **audit_logs**: tenant_id, actor_id, action, resource_type, resource_id, meta

## Key Indexes
- `prayer_times` unique (mosque_id, date)
- `donations` index on stripe ids
- `audit_logs` index on tenant_id + created_at
