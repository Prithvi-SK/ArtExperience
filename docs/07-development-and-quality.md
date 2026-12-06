# 07 — Development Workflow and Quality

## 1. Backend conventions
- Python 3.12+ unless dependency/runtime constraints require otherwise; pin the chosen version.
- FastAPI, Pydantic, SQLAlchemy 2.x, Alembic, Uvicorn, HTTPX.
- One independent app, config, migrations, tests, Dockerfile, and dependency manifest per service.
- Layer responsibilities: API/router → application/service → repository → database models.
- Keep business logic out of routers.
- Use dependency injection for DB sessions and authenticated principal.
- Explicit transaction boundaries.
- Use UTC-aware timestamps and UUIDs.

## 2. Frontend conventions
- TypeScript strict mode.
- Feature-oriented modules; avoid giant components.
- Separate API DTOs from view models where useful.
- ESLint + Prettier.
- Accessible components and responsive behavior.
- Keep loading/error states explicit.

## 3. Tests
- Unit tests for domain/application logic.
- Integration tests against disposable PostgreSQL/Redis where required.
- API tests for validation, auth, role checks, ownership, and private-data leakage.
- Playwright tests for critical user journeys.
- Test migrations from an empty database and upgrade path.
- Include idempotency/retry tests for background processing.

## 4. Quality gates
Backend:
- Ruff lint and format check.
- Pytest.
- Optional gradual mypy.
Frontend:
- ESLint.
- Prettier check.
- `tsc --noEmit`.
- Vitest/unit tests.
- Production build.
CI should fail on required checks.

## 5. Service template
Each service should contain:
```text
service-name/
  app/
    api/
    core/
    models/
    schemas/
    repositories/
    services/
    main.py
  migrations/
  tests/
  Dockerfile
  pyproject.toml
  README.md
```
Do not create shared ORM models across services. Shared packages should be limited to stable contracts and cross-cutting utilities.

## 6. Git workflow
- Small feature branches and pull requests.
- Conventional commit style is recommended.
- No secrets or real user data in commits.
- Update architecture/API docs when service contracts change.
- Keep generated lockfiles committed.
