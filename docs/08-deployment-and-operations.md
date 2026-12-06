# 08 — Deployment and Operations

## 1. Proposed initial hosting
| Concern | Proposed service |
|---|---|
| DNS | Cloudflare DNS |
| Frontend | Cloudflare Pages |
| Backend containers | Google Cloud Run |
| PostgreSQL | Google Cloud SQL |
| Artwork media | Google Cloud Storage |
| Container registry | Artifact Registry |
| Secrets | Secret Manager |
| Logs/metrics | Cloud Logging + Cloud Monitoring |
| Tracing | OpenTelemetry |

This is a proposed architecture, not a final pricing commitment. Check current pricing and regional availability before creating resources.

## 2. Cost controls
- Keep services scale-to-zero where practical.
- Cloud SQL may incur ongoing costs even when APIs are idle.
- Avoid creating a managed Redis instance until background jobs actually need it; for local development use Docker Redis. Evaluate a low-cost managed/self-hosted option and its reliability/security trade-offs before production.
- Set budgets and billing alerts.
- Keep Cloud Run min instances at zero initially.
- Set max instances and conservative DB connection pools.
- Avoid unnecessary load balancers, API gateways, queues, WAF/CDN add-ons, and multi-region infrastructure for MVP.

## 3. Environments
- Local: Docker Compose.
- Staging: isolated project/resources and test data.
- Production: separate project/resources, restricted IAM, backups, monitoring.
Never point local/staging at production data.

## 4. CI/CD
GitHub Actions:
1. Install dependencies.
2. Lint and type-check.
3. Run unit/integration tests.
4. Build frontend and containers.
5. Scan dependencies/images where practical.
6. Push tagged images to Artifact Registry.
7. Run migrations as a controlled release job.
8. Deploy Cloud Run services.
9. Smoke-test health and key APIs.
Use workload identity federation rather than long-lived cloud service-account keys where supported.

## 5. Database operations
- One Cloud SQL PostgreSQL instance, separate schemas and database roles per service.
- Use TLS/private connectivity according to hosting setup.
- Size SQLAlchemy pools conservatively; account for Cloud Run instance scaling.
- Migrations are service-owned and run in release pipeline.
- Automated backups and point-in-time recovery if budget permits.
- Perform a restore drill before production launch.

## 6. Observability
- Structured JSON logs with request/correlation IDs.
- Metrics: request count, latency, error rate, DB pool usage, queue depth, worker failures.
- Traces across service-to-service calls with OpenTelemetry.
- Alerts for elevated 5xx, failed deployments, DB connection exhaustion, and stuck outbox events.
- Never include passwords, tokens, or private artist content in telemetry.

## 7. Release and rollback
- Deploy staging first.
- Use backward-compatible schema changes (expand/contract).
- Keep previous container image available.
- Roll back service image independently when possible.
- Do not automatically reverse destructive DB migrations; restore or apply a forward fix.
