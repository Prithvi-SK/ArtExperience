from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient

from app.core import checks
from app.core.config import Settings, get_settings
from app.main import app


@pytest.fixture
def client() -> Generator[TestClient]:
    def override_settings() -> Settings:
        return Settings(
            app_name="identity-service-test",
            environment="test",
            log_level="WARNING",
            host="127.0.0.1",
            port=8000,
            database_url="postgresql://artexp:artexp_dev_change_me@localhost:5432/artexperience",
            redis_url="redis://localhost:6379/0",
        )

    app.dependency_overrides[get_settings] = override_settings
    yield TestClient(app)
    app.dependency_overrides.clear()
    get_settings.cache_clear()


def test_health_returns_ok(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "identity-service-test",
    }


def test_ready_returns_ready_when_dependencies_reachable(
    client: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(checks, "check_database", lambda url: True)
    monkeypatch.setattr(checks, "check_redis", lambda url: True)

    response = client.get("/ready")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ready",
        "service": "identity-service-test",
        "environment": "test",
        "checks": {"database": "ok", "redis": "ok"},
    }


def test_ready_returns_503_when_a_dependency_is_down(
    client: TestClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(checks, "check_database", lambda url: True)
    monkeypatch.setattr(checks, "check_redis", lambda url: False)

    response = client.get("/ready")

    assert response.status_code == 503
    body = response.json()
    assert body["status"] == "not_ready"
    assert body["checks"] == {"database": "ok", "redis": "unavailable"}
