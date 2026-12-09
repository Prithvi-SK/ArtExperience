from typing import Annotated, Any

from fastapi import APIRouter, Depends

from app.core.config import Settings, get_settings

router = APIRouter(tags=["health"])

SettingsDep = Annotated[Settings, Depends(get_settings)]


@router.get("/health")
def health(settings: SettingsDep) -> dict[str, str]:
    """Liveness: process is up."""
    return {"status": "ok", "service": settings.app_name}


@router.get("/ready")
def ready(settings: SettingsDep) -> dict[str, Any]:
    """Readiness: OK to receive traffic (dependency checks added in later phases)."""
    checks: dict[str, str] = {}

    if settings.database_url:
        checks["database"] = "configured"
    if settings.redis_url:
        checks["redis"] = "configured"

    return {
        "status": "ready",
        "service": settings.app_name,
        "environment": settings.environment,
        "checks": checks,
    }
