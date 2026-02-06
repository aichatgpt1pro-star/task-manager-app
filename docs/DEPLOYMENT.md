# Deployment Guide

## Local (Docker Compose)
```bash
docker compose up --build
```

## Production (Kubernetes Outline)
- Deploy Postgres and Redis as managed services or stateful sets.
- Build API container and deploy behind an ingress controller.
- Deploy Next.js apps with separate services.
- Use a secrets manager for JWT and Stripe secrets.

Example manifests (outline):
- `Deployment` + `Service` for API and web apps.
- `Ingress` with TLS for `admin.example.com` and `mosque.example.com`.
- `CronJob` for daily prayer time recompute.
