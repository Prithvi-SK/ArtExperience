# 04 — Service Boundaries and API Contracts

All endpoints are illustrative contracts. Use `/api/v1` version prefix. Return JSON, consistent error envelopes, pagination, request IDs, and OpenAPI docs. Confirm exact schemas before implementing.

## 1. Identity Service
- `POST /api/v1/auth/register` — create Artist account (Admin bootstrap is a separate secure operation).
- `POST /api/v1/auth/login`
- `POST /api/v1/auth/refresh`
- `POST /api/v1/auth/logout`
- `POST /api/v1/visitor-sessions` — issue anonymous visitor session.
- `GET /api/v1/me`
- `GET /health`, `GET /ready`

Never expose password hashes. Hash passwords with Argon2id. Rate-limit login and registration.

## 2. Artwork Service
Admin:
- `POST /api/v1/admin/exhibitions`
- `PATCH /api/v1/admin/exhibitions/{exhibition_id}`
- `GET /api/v1/admin/exhibitions`
- `PATCH /api/v1/admin/exhibitions/{exhibition_id}/status`

Artist:
- `GET /api/v1/exhibitions?status=active`
- `POST /api/v1/artworks`
- `GET /api/v1/artworks?mine=true`
- `GET /api/v1/artworks/{artwork_id}`
- `PATCH /api/v1/artworks/{artwork_id}`
- `POST /api/v1/artworks/{artwork_id}/publish`
- `GET /api/v1/artworks/{artwork_id}/private-details`
- `PUT /api/v1/artworks/{artwork_id}/private-details`

Public:
- `GET /api/v1/public/artworks/{artwork_id}`
- `GET /api/v1/public/artworks/{artwork_id}/qr-resolution/{code}`

Artwork creation must validate that exhibition exists and is active. Ownership must be checked on every artist mutation. Public serializers must explicitly allow-list fields.

## 3. Interpretation Service
- `POST /api/v1/artworks/{artwork_id}/interpretations`
- `GET /api/v1/artworks/{artwork_id}/interpretations?cursor=...`
- `POST /api/v1/interpretations/{id}/reports`
- Artist moderation endpoints only if moderation workflow is approved.
Validate artwork publication/visibility via a documented service-to-service contract or trusted event projection.

## 4. Emotion Service
- `GET /api/v1/emotions/catalogue`
- `POST /api/v1/artworks/{artwork_id}/emotions`
- `GET /api/v1/artist/artworks/{artwork_id}/emotion-summary`
- `PUT /api/v1/artist/artworks/{artwork_id}/intended-emotions` (only if Emotion Service owns this data; otherwise route through Artwork Service).

## 5. Discovery Service
- `POST /api/v1/artist/artworks/{artwork_id}/hidden-details`
- `PATCH /api/v1/artist/hidden-details/{id}`
- `GET /api/v1/public/artworks/{artwork_id}/discoverable-details`
- `POST /api/v1/public/hidden-details/{id}/attempts`
- `POST /api/v1/artist/challenges`
- `GET /api/v1/public/challenges/{id}`
- `POST /api/v1/public/challenges/{id}/attempts`
- `GET /api/v1/public/visitor-progress`
Do not return hidden answers before the interaction state allows reveal.

## 6. Analytics Service
- `GET /api/v1/artist/artworks/{artwork_id}/analytics`
- `GET /api/v1/artist/analytics/overview`
Only the owning Artist can access artwork analytics. Admin-wide analytics are not part of MVP unless explicitly approved.

## 7. Standard API conventions
Success response: resource or `{ "data": ..., "meta": ... }`.
Error response:
```json
{
  "error": {
    "code": "RESOURCE_NOT_FOUND",
    "message": "The requested resource was not found.",
    "request_id": "..."
  }
}
```
- Use UUID identifiers.
- UTC timestamps in ISO 8601.
- Paginate list endpoints; use cursor pagination for growing visitor feeds.
- Validate request bodies with Pydantic.
- Use 201 for creation, 204 for successful no-content deletes, 401 unauthenticated, 403 forbidden, 404 absent/inaccessible resource, 409 conflicts, 422 validation errors, 429 rate limit.
- Do not leak whether another artist owns a private resource; 404 may be preferable to 403 for inaccessible IDs.
- Generate OpenAPI schemas and keep API examples/tests in sync.
