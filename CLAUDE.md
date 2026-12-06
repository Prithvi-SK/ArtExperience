# Claude Code Instructions

## Start here
Read `README.md` and every file in `docs/` before proposing or changing architecture. Treat the product scope and architecture decisions in these documents as the current source of truth.

## Product constraints
- Exactly three roles: **Admin, Artist, Visitor**.
- No organiser role, organisation accounts, memberships, tenant model, or exhibition event-management features.
- An Admin creates and manages simple exhibition catalogue records. An Artist selects one exhibition when creating an artwork. An exhibition has no other workflow or functionality.
- The core product is artwork-centred: interpretation sharing, emotional fingerprint, hidden-detail discovery, and visitor treasure-hunt activity.
- Both visitor and artist experiences are mobile-first websites/PWA. Admin pages can be a small responsive route group.
- Do not require visitor registration for MVP; support anonymous visitor sessions.
- Do not introduce an LLM into the MVP unless explicitly approved.

## Engineering constraints
- Use the documented monorepo and service boundaries.
- Six backend services: Identity, Artwork, Interpretation, Emotion, Discovery, Analytics.
- One PostgreSQL instance with service-owned schemas; do not create one database instance per service.
- Services own their data. Do not directly query or mutate another service's schema.
- Browser calls service APIs directly for MVP; no API gateway initially.
- Redis/RQ is for background work/cache, not the source of truth or a durable event log. Use an outbox for important asynchronous events.
- Keep deployment cost-conscious. Do not add infrastructure not documented or justified.
- Keep secrets out of source control. Add `.env.example`, never real credentials.
- Validate all inputs and enforce authorization inside each service, not only in the frontend.

## Working style
1. Work in small, reviewable phases. Do not implement the entire platform in one pass.
2. Before a phase, state scope, assumptions, files to change, and acceptance criteria.
3. Do not silently invent product behavior. Ask concise questions when a decision materially affects security, data model, API compatibility, or UX. For minor choices, document the assumption.
4. Prefer boring, maintainable solutions over premature abstraction.
5. Add tests with each feature. Include migration changes and update docs/API contracts when behavior changes.
6. Never claim a command/test passed unless you actually ran it. Report failures and skipped checks honestly.
7. Do not overwrite user work. Inspect the repository and git status first.
8. Keep dependencies minimal and pin/manage them consistently.
9. Use structured logs; never log passwords, tokens, private artwork meaning, or sensitive visitor content.
10. After implementation, summarize changes, commands run, results, and next step.

## Initial task
When asked to begin, implement **Phase 0 only** from `docs/09-implementation-roadmap.md`: repository foundation, local development shell, Docker Compose for PostgreSQL and Redis, service template/health endpoint, frontend shell, configuration examples, and basic quality checks. Do not implement product features in Phase 0.
