# 02 — High-Level Design (HLD)

## 1. System context
The platform has one web frontend and six backend services. It supports three roles: Admin, Artist, Visitor. The platform is centred on artworks. Exhibitions are simple catalogue/grouping records created by Admin and selected by Artists when creating artworks.

```mermaid
flowchart TD
    A[Visitor browser / PWA] --> FE[React web frontend]
    B[Artist browser / PWA] --> FE
    C[Admin browser] --> FE
    FE --> ID[Identity Service]
    FE --> AW[Artwork Service]
    FE --> IN[Interpretation Service]
    FE --> EM[Emotion Service]
    FE --> DI[Discovery Service]
    FE --> AN[Analytics Service]
    ID --> PG[(PostgreSQL)]
    AW --> PG
    IN --> PG
    EM --> PG
    DI --> PG
    AN --> PG
    IN --> RQ[(Redis / RQ)]
    EM --> RQ
    DI --> RQ
    RQ --> WK[Background worker]
    WK --> PG
    AW --> GCS[(Object storage)]
```

## 2. Architecture style
- Modular monorepo; independently deployable backend services.
- REST/JSON APIs over HTTPS.
- Database-per-service ownership at the **schema and access boundary**, while sharing one PostgreSQL instance initially.
- Direct frontend-to-service API calls; no gateway for MVP.
- Asynchronous analytics updates through an outbox + worker.
- Object storage for artwork images; database stores object keys and metadata, not image blobs.

## 3. Service responsibilities
### Identity Service
Accounts, password hashing, login, token lifecycle, role claims, anonymous visitor session issuance/validation if centralised.

### Artwork Service
Exhibition CRUD, artwork CRUD, ownership, publication status, image metadata/object references, QR identifiers, artist-private meaning and intended emotion data. This service owns exhibition and artwork records.

### Interpretation Service
Visitor interpretation submissions, visibility, pagination, reporting/moderation hooks, and outbox records.

### Emotion Service
Emotion taxonomy, visitor emotion submissions, duplicate policy, intended artist emotion (or private reference linked through Artwork Service—choose one owner and document it), aggregate emotion results.

### Discovery Service
Hidden-detail region definitions, hints, reveal attempts, treasure-hunt challenges, QR resolution, answers, attempts, points, and visitor progress.

### Analytics Service
Read-optimised aggregate metrics for artist dashboards. It owns derived aggregates, not canonical visitor submissions.

## 4. Data ownership
Each service owns its schema and database credentials. No service reads another service's tables directly. Cross-service references use opaque IDs and API/event contracts. The Artwork Service may enforce a real FK between `artworks.exhibition_id` and `exhibitions.id`, since both are within its schema.

Suggested schemas:
- `identity_schema`
- `artwork_schema`
- `interpretation_schema`
- `emotion_schema`
- `discovery_schema`
- `analytics_schema`

## 5. Communication
- Browser → service: HTTPS REST.
- Service → service: REST only where synchronous validation/data is required.
- Service → background processing: transactional outbox record in same transaction as business write; worker publishes/enqueues idempotent jobs through Redis/RQ.
- Redis is not the system of record. If Redis loses a queued job, pending outbox rows must be reprocessed.
- Use versioned event payloads and idempotency keys for consumers.

## 6. Authentication and authorization
- Admin and Artist accounts authenticate through Identity Service.
- Visitor can use anonymous session token for MVP.
- Access tokens are short-lived and signed; refresh strategy must use secure HttpOnly cookies or a vetted identity solution.
- Each service validates tokens and enforces role and resource ownership.
- Public APIs return only public artwork data. Private intended meaning, hidden answers, and unrevealed explanations require explicit authorization/state checks.
- Do not put long-lived credentials in browser local storage.

## 7. Frontend
One React + TypeScript + Vite application:
- `/visit/*` visitor experience
- `/dashboard/*` artist experience
- `/admin/*` admin experience
Shared responsive components, route guards for UX, typed API clients, query/cache layer, error/loading states.

## 8. Deployment target (proposed)
- Frontend: Cloudflare Pages.
- Backend APIs/workers: Google Cloud Run.
- PostgreSQL: Google Cloud SQL.
- Images: Google Cloud Storage.
- Container images: Artifact Registry.
- Secrets: Secret Manager.
- Logs/metrics: Cloud Logging and Cloud Monitoring; OpenTelemetry instrumentation.
This is a proposed direction, not a claim that all services are free. Verify current regional pricing, quotas, network egress, Cloud SQL minimum cost, and Redis hosting cost before committing.

## 9. Reliability and operations
- Health and readiness endpoints per service.
- Database migrations run as controlled release steps.
- Connection pools sized conservatively because multiple Cloud Run services share Cloud SQL.
- Backups and restore drills.
- Retry with exponential backoff and dead-letter/failure state for background jobs.
- Idempotent consumers and outbox replay.
- CI: lint, type checks, tests, build, container scan where practical.
- Staging before production; documented rollback.

## 10. Key trade-offs
- Six services create operational overhead; keep boundaries clear and avoid premature distributed transactions.
- One PostgreSQL instance reduces cost but is not full physical isolation.
- Direct frontend routing avoids gateway cost/complexity but requires careful CORS, auth, rate limiting, and endpoint configuration.
- Redis/RQ is simpler than Kafka/SQS for MVP but needs outbox-driven recovery for important work.
