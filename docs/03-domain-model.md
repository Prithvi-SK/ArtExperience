# 03 — Domain Model and Data Ownership

## 1. Core entities
```mermaid
erDiagram
    USER ||--o{ ARTWORK : creates
    EXHIBITION ||--o{ ARTWORK : groups
    ARTWORK ||--o{ INTERPRETATION : receives
    ARTWORK ||--o{ EMOTION_RESPONSE : receives
    ARTWORK ||--o{ HIDDEN_DETAIL : contains
    ARTWORK ||--o{ CHALLENGE : has
    VISITOR_SESSION ||--o{ INTERPRETATION : submits
    VISITOR_SESSION ||--o{ EMOTION_RESPONSE : submits
    VISITOR_SESSION ||--o{ CHALLENGE_ATTEMPT : makes
    ARTWORK ||--o{ ARTWORK_METRIC : aggregates
```

## 2. Schema ownership (initial proposal)
### identity_schema
- `users`: id UUID PK, email unique, password_hash, role enum (`ADMIN`, `ARTIST`), status, created_at, updated_at.
- `visitor_sessions`: id UUID PK, token_hash or opaque session identifier, expires_at, created_at, last_seen_at.
Do not store raw session secrets. If registered Visitors are later introduced, revise role/account model deliberately.

### artwork_schema
- `exhibitions`: id UUID PK, name, description nullable, cover_object_key nullable, status (`ACTIVE`, `INACTIVE`), created_by, created_at, updated_at.
- `artworks`: id UUID PK, artist_id (opaque identity user ID), exhibition_id FK, title, description, image_object_key, status (`DRAFT`, `PUBLISHED`, `ARCHIVED`), created_at, updated_at.
- `artwork_private_details`: artwork_id PK/FK, intended_meaning, intended_emotion_config JSONB or normalized child table, updated_at.
- `artwork_media`: id, artwork_id, object_key, media_type, width, height, file_size, created_at.
- `qr_codes`: id, artwork_id, public_code_hash/unique code, status, created_at.
Store IDs from other services as opaque UUIDs; do not create cross-schema FKs.

### interpretation_schema
- `interpretations`: id, artwork_id, visitor_session_id, body, visibility, created_at, updated_at, moderation_status.
- `reports`: id, interpretation_id, reporter_session_id, reason, status, created_at.
- `outbox_events`: id, aggregate_id, event_type, payload JSONB, created_at, published_at, attempts.

### emotion_schema
- `emotion_types`: id, key unique, label, active.
- `emotion_responses`: id, artwork_id, visitor_session_id, emotion_type_id, optional_note, created_at.
- Optional unique constraint on `(artwork_id, visitor_session_id, emotion_type_id)` if one response per emotion per artwork is selected.
- `outbox_events`.

### discovery_schema
- `hidden_details`: id, artwork_id, artist_id, label, explanation, region JSONB (normalised x/y/w/h or polygon), sort_order, active.
- `hidden_detail_hints`: id, hidden_detail_id, sequence, hint_text.
- `challenges`: id, artist_id, title, instructions, challenge_type, configuration JSONB, points, active.
- `challenge_artworks`: challenge_id, artwork_id (if a challenge can include multiple artworks).
- `challenge_attempts`: id, challenge_id, visitor_session_id, answer, correctness, points_awarded, created_at.
- `visitor_progress`: id, challenge_id, visitor_session_id, status, score, updated_at.
- `outbox_events`.

### analytics_schema
- `artwork_metrics`: artwork_id, metric_key, metric_value, updated_at.
- `daily_metrics`: artwork_id, metric_date, views, interpretation_count, emotion_response_count, hidden_detail_discoveries, challenge_completions.
- Add unique keys to make aggregate updates idempotent.

## 3. Important invariants
- Every artwork has one exhibition in the initial product model.
- Only Admin manages exhibitions.
- Artist may create/edit only their own artworks.
- Only active exhibitions are selectable for new artwork creation.
- Public artwork response must not include private intended meaning or hidden-detail answer data.
- Other services do not own canonical artwork or exhibition metadata.
- Analytics are derived and may be eventually consistent.
- Anonymous visitor identifiers must be unguessable and should not expose personal information.

## 4. Data model decisions to confirm
- Can artists move a published artwork to another exhibition?
- Can one visitor submit multiple interpretations?
- Can visitors edit/delete submissions?
- Can an emotion response be changed, or only added once?
- Should a challenge belong to one artwork or span multiple artworks?
- Are hidden regions rectangles, polygons, or both?
- How/when is intended meaning revealed?
- Visitor session expiry and data retention period.
Do not lock these decisions into migrations until product owner confirms them.
