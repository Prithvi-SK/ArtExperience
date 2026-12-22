# Art Interpretation Platform

A mobile-first web platform that lets artists share artworks and their intended meaning while visitors interpret, emotionally respond to, and discover details within artworks.

## User roles
- **Admin:** creates and manages simple exhibition catalogue entries.
- **Artist:** manages their own artworks, chooses an exhibition when adding an artwork, records intended meaning/emotions, marks hidden details, and views aggregated insights.
- **Visitor:** explores artworks and uses the four visitor-facing features. Visitor participation can be anonymous in the MVP.

## Core features
1. **Interpretation sharing:** visitors submit short interpretations, read other interpretations, and optionally reveal the artist's intended meaning when permitted.
2. **Treasure hunt:** visitors complete artwork-centred discovery challenges, scan QR codes, answer questions, and earn points/progress. This is visitor functionality, not exhibition administration.
3. **Emotional fingerprint:** visitors choose emotion tags and optionally add a note; aggregate audience responses can be compared with the artist's intended emotional response.
4. **Hidden-detail discovery:** artists mark regions on an artwork image; visitors tap regions, receive hints/feedback, and discover explanations.

## Architecture summary
- One React + TypeScript + Vite frontend, mobile-first, with visitor, artist dashboard, and admin route groups.
- Six independently deployable FastAPI services: Identity, Artwork, Interpretation, Emotion, Discovery, Analytics.
- One PostgreSQL instance with six service-owned schemas.
- Redis + RQ for selected background work; PostgreSQL remains the source of truth.
- Cloudflare Pages for frontend and Google Cloud Run/Cloud SQL/Cloud Storage as the proposed cost-conscious hosting direction. Validate live pricing before deployment.

## Prerequisites

Install before local development (Phase 0):

| Tool | Purpose |
|------|---------|
| [Docker Desktop](https://www.docker.com/products/docker-desktop/) | PostgreSQL and Redis via Compose |
| [Git](https://git-scm.com/) | Version control |
| [Node.js](https://nodejs.org/) LTS (or current) + **npm** | Frontend (Vite / React) |
| [uv](https://docs.astral.sh/uv/) | Python deps for backend services |
| **Python 3.12+** | FastAPI services (Identity service targets 3.13) |

Optional: DBeaver (Postgres), Postman (API checks), [GitHub CLI](https://cli.github.com/) (`gh`).

## Local development

All commands assume the repository root unless a step says otherwise.

### 1. Environment files

Copy examples and adjust **only on your machine**. Never commit real `.env` files.

```bash
cp infrastructure/.env.example infrastructure/.env
cp services/identity/.env.example services/identity/.env
```

Defaults match `infrastructure/docker-compose.yml` and local Identity service settings.

### 2. Start PostgreSQL and Redis

```bash
docker compose -f infrastructure/docker-compose.yml up -d
docker compose -f infrastructure/docker-compose.yml ps
```

Both services should report **healthy**. To stop:

```bash
docker compose -f infrastructure/docker-compose.yml down
```

### 3. Identity service (FastAPI)

Phase 0 includes one placeholder service with `/health` and `/ready`.
`/ready` pings PostgreSQL and Redis, so start Compose first (step 2); it
returns `503` while either is down.

```bash
cd services/identity
uv sync --group dev
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Verify:

- http://localhost:8000/health
- http://localhost:8000/ready
- http://localhost:8000/docs

### 4. Frontend (Vite)

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the URL printed by Vite (typically http://localhost:5173).

### 5. Quality checks

Run the same checks as [CI](.github/workflows/ci.yml):

**Identity service** (`services/identity`):

```bash
uv sync --group dev
uv run ruff check app tests
uv run ruff format --check app tests
uv run pytest -v
```

**Frontend** (`frontend`):

```bash
npm ci
npm run lint
npm run format:check
npm run typecheck
npm test
npm run build
```

## Repository layout (Phase 0)

```text
frontend/              React + TypeScript + Vite
services/identity/     FastAPI placeholder (health endpoints)
workers/               placeholder (background workers, Phase 5)
shared/                placeholder (stable shared contracts, later)
infrastructure/        docker-compose.yml for local Postgres + Redis
docs/                  Product and architecture documentation
.github/workflows/     CI
```

## Documents

Read `CLAUDE.md` first, then all documents under `docs/`.