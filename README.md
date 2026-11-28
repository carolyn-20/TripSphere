# TripSphere — Travel Search, Hotel Inventory & Reservation Platform

A runnable educational full-stack hotel booking platform starter implementing the 15 assessment themes through one integrated application.

## Features
- Destination/property search and hotel detail pages
- Room types, guest capacity and inventory count
- Traveler registration/login with JWT
- Manager role property creation and room-type management
- Availability checks and reservation holds (10-minute expiry)
- Reservation confirmation through mock payment; failure can be simulated via API
- Traveler booking list and cancellation with simulated refund
- PostgreSQL schema and seed properties
- Python FastAPI pricing endpoint with Decimal money calculations and recommendation ranking
- Docker Compose stack, health endpoint, and GitHub Actions test workflow

## Requirements
Docker Desktop with Docker Compose. For non-container development: Node 20+, Python 3.12+, PostgreSQL 16, Redis 7.

To install the Python pricing service dependencies from the repository root:
```bash
py -m pip install -r apps\pricing\requirements.txt
```
The `-r` option tells pip to install the packages listed in that requirements file.

## Quick start
1. Copy `.env.example` to `.env` and replace secrets.
2. From this directory run:
   ```bash
   docker compose up --build
   ```
3. Open the app: http://localhost:3000
   - Express API health: http://localhost:4000/health
   - Pricing API docs: http://localhost:8000/docs

The PostgreSQL init scripts create schema and sample hotel data on the first fresh volume. To reset demo data (this deletes DB data):
```bash
docker compose down -v
docker compose up --build
```

## Deploy to Render
1. Push the repository to GitHub and create a Blueprint in Render using the repository's `render.yaml`.
2. When prompted, set `NEXT_PUBLIC_API_URL` to the public API URL followed by `/api` (for example, `https://tripsphere-api.onrender.com/api`).
3. Deploy the Blueprint. The API initializes the PostgreSQL schema and sample properties on startup.

The Blueprint creates the web app, API, pricing service, and PostgreSQL database on Render's free plans. Free services may sleep when idle, and free PostgreSQL databases are temporary; use an appropriate paid plan for persistent production data.

## Demo flow
1. Create an account at `/login` (choose Traveler or Manager during registration).
2. Search stays, open a property and select a room.
3. Enter dates and guest details in checkout, then reserve with the demo payment.
4. View bookings at `/bookings`; cancel confirmed bookings to exercise the simulated refund.
5. Register as a manager and create properties/room types at `/manager`.

## API examples
- `POST /api/auth/register` — `{name,email,password,role?}`
- `POST /api/auth/login` — `{email,password}`
- `GET /api/properties?city=Bengaluru`
- `GET /api/properties/:id`
- `POST /api/properties` (manager/admin)
- `POST /api/properties/:id/rooms` (owner manager/admin)
- `GET /api/bookings/availability?room_type_id=...&check_in=YYYY-MM-DD&check_out=YYYY-MM-DD`
- `POST /api/bookings/holds` (authenticated)
- `POST /api/bookings/:id/pay` (authenticated; optional `simulate_failure:true`)
- `GET /api/bookings/mine` (authenticated)
- `POST /api/bookings/:id/cancel` (owner/admin)
- `GET /api/admin/summary`

Swagger docs for the Python service: `/docs`; endpoints `POST /price`, `POST /rank`.

## Test
```bash
npm test
cd apps/pricing && pytest
```

## Environment
See `.env.example`. Never commit production credentials. Sandbox/mock payment is the only payment mode included.

## Security and limitations
This is an educational demo, not production-ready. Use HTTPS, secure cookie-based sessions/refresh-token rotation, stronger RBAC, rate limiting, audit trails, real provider webhook signature verification, payment reconciliation, email service, background hold-expiry worker, robust date/time-zone handling, production migration tooling, monitoring and backup/restore validation before real deployment. The admin summary endpoint and demo admin UI are not yet role-gated. The manager portal is API-role protected but needs additional UX for listing/editing properties. Sample images use remote Unsplash URLs.
