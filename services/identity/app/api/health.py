from typing import Annotated, Any

from fastapi import APIRouter, Depends, Response, status

from app.core import checks
from app.core.config import Settings, get_settings

router = APIRouter(tags=["health"])

SettingsDep = Annotated[Settings, Depends(get_settings)]


@router.get("/health")
def health(settings: SettingsDep) -> dict[str, str]:
    """Liveness: process is up."""
    return {"status": "ok", "service": settings.app_name}


@router.get("/ready")
def ready(settings: SettingsDep, response: Response) -> dict[str, Any]:
    """Readiness: PostgreSQL and Redis are reachable. Returns 503 otherwise."""
    results: dict[str, str] = {}

    if settings.database_url:
        ok = checks.check_database(settings.database_url)
        results["database"] = "ok" if ok else "unavailable"
    else:
        results["database"] = "not_configured"

    if settings.redis_url:
        ok = checks.check_redis(settings.redis_url)
        results["redis"] = "ok" if ok else "unavailable"
    else:
        results["redis"] = "not_configured"

    is_ready = all(v == "ok" for v in results.values())
    if not is_ready:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE

    return {
        "status": "ready" if is_ready else "not_ready",
        "service": settings.app_name,
        "environment": settings.environment,
        "checks": results,
    }
