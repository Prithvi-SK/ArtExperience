# 13 — Phase 0 Implementation Task

Use this task as the first Claude Code implementation request.

## Before coding
1. Read `CLAUDE.md`, `README.md`, and all documents in `docs/`.
2. Inspect current directory, files, git status, and installed runtimes.
3. Do not overwrite existing work.
4. Present proposed directory tree and note unresolved decisions.

## Implement only
- Monorepo directories for `frontend/`, `services/`, `workers/`, `shared/`, `infrastructure/`, `docs/`, `.github/workflows/`.
- React + TypeScript + Vite frontend shell.
- FastAPI template for one placeholder service (do not scaffold all six full services yet) with `/health` and `/ready`.
- Docker Compose with PostgreSQL and Redis for local development.
- Example environment files with placeholders only.
- Basic lint/format/test configuration.
- A root README with exact local startup commands.
- A minimal CI workflow running available frontend/backend checks.

## Do not implement
- Authentication or database business tables.
- Exhibition, artwork, interpretation, emotion, challenge, or analytics features.
- Cloud resources or Terraform provisioning.
- API gateway, Kafka, SQS, Kubernetes, or extra infrastructure.
- Six copies of a service template before the first one is reviewed.

## Acceptance criteria
- A new developer can follow README and start local dependencies.
- Frontend dev server starts and displays a placeholder landing page.
- FastAPI app starts and health endpoint responds.
- PostgreSQL and Redis pass health checks in Compose.
- Example env files contain no secrets.
- Lint/test/build commands are documented and run.
- Claude reports exact command output summary and any remaining failures.
