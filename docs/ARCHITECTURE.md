# System Architecture

## Services
- **API Service (FastAPI)**: multi-tenant REST API, auth, prayer times, donations.
- **Postgres**: primary datastore with tenant-scoped tables.
- **Redis**: caching, rate limits, job queues.
- **Object Storage (S3-compatible)**: media assets.
- **Stripe**: payments + Connect for payouts.
- **Notification Providers**: Firebase/APNS, email.

## Data Flow
1. Admins update prayer settings or upload timetables.
2. Prayer time calculator writes materialized per-day entries.
3. Mobile/public web fetch prayer times and content via API.
4. Donations use Stripe; webhooks update donation status.
5. Signage devices pair and sync playlists.

## Deployment Topology
- API behind load balancer.
- CDN for public web and assets.
- Background worker for async tasks (recompute times, notifications).

## Diagram Description
```
[Clients: Mobile, Web Admin, Public Web, Signage]
     -> [API Gateway / FastAPI]
         -> [Postgres]
         -> [Redis]
         -> [S3]
         -> [Stripe]
         -> [Notifications]
```
