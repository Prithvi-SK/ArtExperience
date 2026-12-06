# 10 — Architecture Decision Records (ADRs)

## ADR-001: One frontend application
**Decision:** One React app with visitor, artist, and admin route groups.
**Reason:** Shared artwork UI and simpler deployment; responsive mobile-first UX.
**Consequence:** Route groups and feature modules need clear boundaries.

## ADR-002: Six backend services
**Decision:** Identity, Artwork, Interpretation, Emotion, Discovery, Analytics.
**Reason:** Separate ownership and deployment for distinct capabilities.
**Consequence:** Distributed service operations add complexity; build sequentially.

## ADR-003: One PostgreSQL instance, service-owned schemas
**Decision:** One managed PostgreSQL instance initially, six schemas and separate DB roles.
**Reason:** Cost and operational simplicity.
**Consequence:** Not physical isolation; connection pooling and permissions are essential.

## ADR-004: Artwork Service owns exhibitions
**Decision:** Exhibition CRUD is a small module within Artwork Service.
**Reason:** Exhibition only groups artworks; it has no independent workflows.
**Consequence:** No separate Exhibition Service.

## ADR-005: Direct frontend-to-service API calls
**Decision:** No central API gateway initially.
**Reason:** Lower initial complexity/cost.
**Consequence:** Configure CORS and auth consistently across all services; frontend must use environment-configured base URLs.

## ADR-006: Redis/RQ for selected background jobs
**Decision:** Use Redis + RQ rather than Kafka/SQS for MVP background processing.
**Reason:** Simpler operational model for modest workload.
**Consequence:** Redis is not durable source of truth; use PostgreSQL outbox, retries, and idempotency.

## ADR-007: Anonymous visitor participation
**Decision:** Visitor can participate without registering in MVP.
**Reason:** Reduce friction and personal-data collection.
**Consequence:** Session expiry, abuse prevention, and retention policy need design.

## ADR-008: Proposed cloud direction
**Decision:** Cloudflare Pages + Google Cloud Run/Cloud SQL/Cloud Storage.
**Reason:** Cost-conscious managed deployment direction.
**Consequence:** Validate pricing, connectivity, regional support, and Redis hosting before provisioning.
