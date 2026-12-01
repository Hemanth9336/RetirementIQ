import json
from uuid import UUID

import pytest
from fastapi.testclient import TestClient

from backend.config import Settings
from backend.main import create_app


@pytest.fixture
def client():
    with TestClient(create_app(Settings())) as app_client:
        yield app_client


def test_health_and_documentation(client):
    for path, status in (("/health/live", "live"), ("/health/ready", "ready")):
        response = client.get(path)
        assert response.status_code == 200
        assert response.json() == {"status": status}
        assert response.headers["cache-control"] == "no-store"
        assert UUID(response.headers["x-request-id"]).version == 4

    assert "Swagger UI" in client.get("/docs").text
    schema_response = client.get("/openapi.json")
    assert schema_response.status_code == 200
    schema = schema_response.json()
    route = schema["paths"]["/api/v1/projections"]["post"]
    operation = route["responses"]
    success = operation["200"]["content"]["application/json"]["schema"]
    assert {item["$ref"].rsplit("/", 1)[-1] for item in success["anyOf"]} == {
        "Projection", "ProjectionDetails",
    }
    assert any(item["name"] == "detail" and not item["required"] for item in route["parameters"])
    assert operation["422"]["content"]["application/json"]["schema"]["$ref"].endswith("/ErrorEnvelope")


def test_request_ids_are_generated_and_logs_omit_sensitive_values(client, caplog):
    caplog.set_level("INFO", logger="retirementiq")
    marker = "synthetic-financial-marker"
    response = client.post(
        "/api/v1/projections",
        params={"query": marker},
        headers={"X-Request-ID": marker},
        json={"unexpected": marker},
    )
    assert response.status_code == 422
    correlation_id = response.headers["x-request-id"]
    assert UUID(correlation_id).version == 4
    assert response.json()["error"]["request_id"] == correlation_id
    assert marker not in response.text
    assert marker not in caplog.text
    record = json.loads(caplog.records[-1].message)
    assert set(record) == {"event", "request_id", "status", "duration_ms"}
    assert record["request_id"] == correlation_id
    assert record["status"] == 422
    assert client.get("/health/live").headers["x-request-id"] != correlation_id


def test_unexpected_error_is_sanitized_and_cors_visible(caplog):
    origin = "https://example.onrender.com"
    api = create_app(Settings(allowed_origins=(origin,)))

    @api.get("/failing-test-route")
    def fail():
        raise RuntimeError("synthetic-sensitive-error")

    caplog.set_level("INFO", logger="retirementiq")
    with TestClient(api) as app_client:
        response = app_client.get("/failing-test-route", headers={"origin": origin})
    assert response.status_code == 500
    assert response.headers["access-control-allow-origin"] == origin
    assert response.json()["error"]["code"] == "INTERNAL_ERROR"
    assert response.headers["x-request-id"] == response.json()["error"]["request_id"]
    assert "synthetic-sensitive-error" not in response.text + caplog.text


def test_environment_settings_and_cors(monkeypatch):
    origin = "https://example.onrender.com"
    monkeypatch.setenv("ALLOWED_ORIGINS", origin)
    monkeypatch.setenv("LOG_LEVEL", "WARNING")
    monkeypatch.setenv("REQUESTS_PER_MINUTE", "33")
    settings = Settings.from_environment()
    assert settings.log_level == "WARNING"
    assert settings.requests_per_minute == 33
    with TestClient(create_app(settings)) as app_client:
        def preflight(request_origin: str):
            return app_client.options("/api/v1/projections", headers={
                "Origin": request_origin,
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "Content-Type",
            })

        allowed = preflight(origin)
        denied = preflight("https://unapproved.example")
        exposed = app_client.get("/health/live", headers={"origin": origin})
    assert allowed.status_code == 200
    assert allowed.headers["access-control-allow-origin"] == origin
    assert "access-control-allow-credentials" not in allowed.headers
    assert exposed.headers["access-control-expose-headers"] == "X-Request-ID"
    assert denied.status_code == 400
    assert denied.json()["error"]["code"] == "CORS_REJECTED"
    assert denied.json()["error"]["request_id"] == denied.headers["x-request-id"]
    assert "access-control-allow-origin" not in denied.headers


@pytest.mark.parametrize("value", ["*", "https://example.com/path", "http://example.com", "https://user@example.com"])
def test_invalid_origin_fails_without_exposing_config(monkeypatch, value):
    monkeypatch.setenv("ALLOWED_ORIGINS", value)
    with pytest.raises(RuntimeError, match="^Invalid API configuration: allowed_origins$") as caught:
        Settings.from_environment()
    assert value not in str(caught.value)
