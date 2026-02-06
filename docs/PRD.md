# Product Requirements Document (PRD)

## Product Vision
Create a multi-tenant, all-in-one digital platform for mosques that delivers worshipper-facing mobile apps, public web presence, donation infrastructure, and admin tooling for prayer times, events, announcements, and digital signage.

## Goals
- End-to-end system with backend + database + admin portal + public web + mobile + signage + widgets.
- Secure, observable, and deployable in production.
- Multi-tenant architecture for thousands of mosques and 1M users.

## Personas
1. **Mosque Admins**: Manage content, schedules, campaigns, and staff roles.
2. **Worshippers**: Discover mosques, see prayer times, follow content, donate.
3. **Super Admins**: Manage tenants, billing plans, platform health, fraud.

## User Stories & Acceptance Criteria

### Tenant & Mosque Management
- **As a super admin**, I can create and manage tenants and assign plans.
  - Acceptance: Tenant CRUD with plan, status, and audit log.
- **As a mosque admin**, I can manage mosque profile data and branding.
  - Acceptance: CRUD fields: address, timezone, geolocation, languages, contact.

### Role-Based Access Control
- **As a mosque owner**, I can assign roles to staff members.
  - Acceptance: Roles: Owner, Admin, Editor, Finance, Imam/Content with enforced permissions on admin APIs.

### Prayer Times
- **As a mosque admin**, I can choose calculation settings and offsets.
  - Acceptance: Save calculation settings, regenerate daily times, and expose next prayer + countdown API.
- **As a mosque admin**, I can upload timetable CSV/Excel.
  - Acceptance: Upload is validated, versioned, and scheduled by effective dates.

### Donations
- **As a worshipper**, I can make one-time or recurring donations.
  - Acceptance: Stripe payment intent/subscription stored with status; receipts generated.
- **As a finance admin**, I can see totals and campaign performance.
  - Acceptance: Admin dashboard shows totals, donors, and campaign progress.

### Announcements & Events
- **As a mosque admin**, I can publish announcements and events with notifications.
  - Acceptance: Published content appears on mobile/public web; can schedule or remove.

### Signage
- **As a mosque admin**, I can pair and manage signage devices.
  - Acceptance: Pairing via device code, device status visible, playlists assigned.

### Observability & Compliance
- **As a platform operator**, I can audit changes to critical content.
  - Acceptance: Audit log entries for donation settings, role changes, and timetable updates.

## Non-Functional Requirements
- Security: JWT auth, OTP login, OWASP best practices.
- Scalability: 10k mosques, 1M users, burst traffic.
- Observability: structured logs, metrics, error tracking hooks.
- Internationalization: English + Arabic, RTL support.

## Out of Scope
- Full WhatsApp integration (only stub).
- Custom hardware kiosk drivers.
