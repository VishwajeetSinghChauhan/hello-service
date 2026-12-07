from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_welcome() -> None:
    response = client.get("/")
    assert response.status_code == 200
    payload = response.json()
    assert payload["service"] == "hello-service"
    assert payload["version"] == "0.1.0"
    assert "Welcome" in payload["message"]


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "hello-service",
        "version": "0.1.0",
    }


def test_prometheus_metrics_and_route_template_labels() -> None:
    assert client.get("/").status_code == 200
    assert client.get("/does-not-exist-123").status_code == 404

    metrics_resp = client.get("/metrics")
    assert metrics_resp.status_code == 200
    body = metrics_resp.text

    assert "http_requests_total" in body
    assert "http_request_duration_seconds_bucket" in body
    assert 'path="/"' in body
    assert 'path="unmatched"' in body
    assert "/does-not-exist-123" not in body
    assert 'path="/metrics"' not in body
