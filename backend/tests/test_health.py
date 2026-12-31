from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "CampusASK API"}


def test_versioned_health_endpoint():
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_unknown_route_uses_consistent_error_format():
    response = client.get("/does-not-exist")

    assert response.status_code == 404
    assert response.json()["error"]["code"] == "http_error"


def test_frontend_origin_is_allowed_by_cors():
    response = client.get(
        "/health",
        headers={"Origin": "http://127.0.0.1:5173"},
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://127.0.0.1:5173"


def test_unlisted_origin_is_not_allowed_by_cors():
    response = client.get(
        "/health",
        headers={"Origin": "https://example.invalid"},
    )

    assert response.status_code == 200
    assert "access-control-allow-origin" not in response.headers
