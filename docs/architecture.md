# TripSphere Architecture

- **Next.js web**: responsive traveler, manager, and demo admin pages.
- **Express API**: authentication, property and room catalog, availability, reservation holds, sandbox payment, cancellation and refund state.
- **FastAPI pricing service**: Decimal-safe pricing and explainable ranking endpoints.
- **PostgreSQL**: source of truth. Reservation creation uses a transaction and locks the room-type row to serialize availability decisions.
- **Redis**: included as an infrastructure dependency for future caching/job queue expansion.

```mermaid
flowchart TD
 Browser[Next.js browser app] --> API[Express REST API]
 API --> DB[(PostgreSQL)]
 API --> Redis[(Redis)]
 API --> Price[FastAPI pricing and ranking]
```

Payments are simulated. No real payment provider is connected. Seeded properties are sample data.
