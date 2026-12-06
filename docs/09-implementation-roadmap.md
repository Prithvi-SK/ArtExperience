# 09 — Implementation Roadmap

Build incrementally. Do not implement every service at once.

## Phase 0 — Engineering foundation
- Inspect repository and preserve existing work.
- Create monorepo structure and root documentation.
- React + TypeScript + Vite shell.
- FastAPI service template with `/health` and `/ready`.
- Docker Compose for local PostgreSQL and Redis.
- `.env.example` files and settings validation.
- Basic linting, formatting, and tests.
- Local developer README.
**Exit criteria:** frontend starts; service starts; health endpoint responds; PostgreSQL/Redis are reachable; quality checks run.

## Phase 1 — Identity and Artwork
- Admin bootstrap process; Admin/Artist login.
- Artist registration.
- Token validation and role authorization.
- Exhibition CRUD for Admin only.
- Active exhibition listing.
- Artwork create/edit/list/detail and ownership.
- Image upload flow and storage abstraction.
- Private intended meaning/emotion configuration.
- QR identifier creation/resolution.
**Exit criteria:** Artist creates an artwork linked to an active exhibition; another Artist cannot access it; public response does not leak private data.

## Phase 2 — Interpretation
- Submit and list interpretations.
- Anonymous visitor sessions.
- Pagination, validation, abuse controls.
- Reveal intended meaning only through an approved flow.
**Exit criteria:** visitor submits and views allowed interpretations; private meaning stays private.

## Phase 3 — Emotional fingerprint
- Emotion catalogue.
- Visitor emotion submission.
- Duplicate/update policy.
- Artist intended emotions.
- Aggregate summary.
**Exit criteria:** aggregate results correct and ownership protected.

## Phase 4 — Hidden details and treasure hunt
- Image-region authoring.
- Hints and reveal states.
- QR discovery.
- Initial artwork-centred challenge and scoring flow.
- Visitor progress.
**Exit criteria:** visitor can complete a challenge without access to unrevealed answers.

## Phase 5 — Analytics and asynchronous processing
- Transactional outbox.
- Redis/RQ worker.
- Idempotent aggregate updates.
- Artist dashboard charts.
- Retry and failure visibility.
**Exit criteria:** replaying an event does not double-count metrics; pending outbox events recover after worker/Redis interruption.

## Phase 6 — Staging and production readiness
- Cloud project and IAM.
- Cloud SQL, storage, Cloud Run.
- Secrets, CORS, domains.
- CI/CD and Terraform.
- OpenTelemetry and alerts.
- Backup/restore and security review.
- Load and end-to-end tests.
**Exit criteria:** repeatable staging deployment, tested rollback, restore procedure, and production checklist signed off.

## Work discipline
For every phase: confirm scope, define acceptance criteria, implement, test, update docs, review security, and only then proceed.
