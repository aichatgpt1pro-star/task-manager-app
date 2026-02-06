# Masjid Platform (All-in-One Digital Platform for Mosques)

## Overview
This repository contains a full-stack scaffold for a multi-tenant mosque platform with an API backend, admin portal, public web presence, mobile app, and signage player.

## Deliverables
- PRD, UX map, architecture, schema, API spec: `docs/`
- Backend service: `backend/`
- Admin portal (Next.js): `web-admin/`
- Public web (Next.js): `public-web/`
- Mobile app (Flutter): `mobile-app/`
- Signage player (Flutter): `signage-app/`

## Local Development
### Prerequisites
- Docker
- Node.js 20+
- Python 3.11
- Flutter 3.19+

### Run with Docker Compose
```bash
docker compose up --build
```

### Backend (local)
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
uvicorn app.main:app --reload
```

### Web Admin
```bash
cd web-admin
npm install
npm run dev
```

### Public Web
```bash
cd public-web
npm install
npm run dev
```

### Mobile App
```bash
cd mobile-app
flutter pub get
flutter run
```

### Signage App
```bash
cd signage-app
flutter pub get
flutter run
```

## Seed Data
```bash
python backend/seed.py
```

## Tests
```bash
pytest backend/tests
```
