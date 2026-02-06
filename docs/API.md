# REST API Spec (Summary)

Base URL: `/api` (mounted at root in the scaffold).

## Auth
- `POST /auth/request-otp`
  - Body: `{ "email": "user@example.com" }`
- `POST /auth/verify`
  - Body: `{ "email": "user@example.com", "otp": "123456" }`
  - Returns: `{ access_token, refresh_token }`

## Mosques
- `POST /mosques`
- `GET /mosques`

## Prayer Times
- `GET /prayer-times/{mosque_id}/today`
- `POST /prayer-times/{mosque_id}/settings`
- `POST /prayer-times/{mosque_id}/timetable`

## Announcements & Events
- `POST /content/announcements`
- `GET /content/announcements`
- `POST /content/events`
- `GET /content/events`

## Donations
- `POST /donations/campaigns`
- `POST /donations`
- `POST /donations/webhooks/stripe`

## Devices
- `POST /devices/pair`
- `POST /devices/heartbeat/{device_code}`

## Admin
- `GET /admin/dashboard`

### Example Donation Payload
```json
{
  "mosque_id": "uuid",
  "campaign_id": "uuid",
  "amount": 100,
  "currency": "SAR",
  "recurring": true
}
```
