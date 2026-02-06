# Code Generation Plan

1. **Backend API (FastAPI)**
   - Models and schemas for multi-tenant core entities.
   - Routers for auth, mosques, prayer times, content, donations, devices, admin dashboard.
2. **Web Admin (Next.js)**
   - Dashboard and admin navigation scaffold.
3. **Public Web (Next.js)**
   - Landing page with prayer times, announcements, events, donations.
4. **Mobile (Flutter)**
   - Home, discover, donate, profile tabs.
5. **Signage (Flutter)**
   - Fullscreen player with prayer board and announcements.
6. **DevOps**
   - Docker compose for local stack.
