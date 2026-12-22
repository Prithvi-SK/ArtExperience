# Identity service

Phase 0 placeholder: a FastAPI app exposing health endpoints only. Accounts,
login, tokens and visitor sessions arrive in Phase 1. This is the template the
other services will copy once it has been reviewed.

## Run

```bash
cp .env.example .env          # local values only; never commit .env
uv sync --group dev
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Local PostgreSQL and Redis come from `infrastructure/docker-compose.yml`
(see the root README).

## Endpoints

| Route | Purpose |
|-------|---------|
| `GET /health` | Liveness: process is up. |
| `GET /ready` | Readiness: pings PostgreSQL and Redis. `200` when both answer, `503` otherwise. |
| `GET /docs`, `/redoc` | OpenAPI UI. There is intentionally no route on `/`. |

## Configuration

Read from environment / `.env` (see `.env.example`): `APP_NAME`, `ENVIRONMENT`,
`LOG_LEVEL`, `HOST`, `PORT`, `DATABASE_URL`, `REDIS_URL`.

## Quality checks

```bash
uv run ruff check app tests
uv run ruff format --check app tests
uv run pytest -v
```

Tests need no Docker: dependency checks are mocked.

## Layout

```text
app/api/            routers
app/core/           settings, dependency checks
app/models|schemas|repositories|services/   empty until Phase 1
migrations/         empty until Phase 1 (Alembic)
```

A Dockerfile is deferred until deployment work (Phase 6).
