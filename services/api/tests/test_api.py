from uuid import UUID

from fastapi.testclient import TestClient
from app.config import Settings
from app.main import create_app


def client():
    return TestClient(create_app(Settings(postgres_password=None)))


def test_health_and_correlation():
    with client() as c:
        response = c.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok", "service": "electrohome-api"}
        UUID(response.headers["X-Request-ID"])


def test_version_and_openapi():
    with client() as c:
        assert c.get("/api/v1/version").json()["version"] == "0.1.0"
        assert {"/health", "/ready", "/api/v1/version"} <= set(c.get("/openapi.json").json()["paths"])


def test_no_db_never_ready():
    with client() as c:
        response = c.get("/ready")
        assert response.status_code == 503
        assert response.json()["error"]["code"] == "DATABASE_UNAVAILABLE"
        assert response.json()["error"]["request_id"] == response.headers["X-Request-ID"]


def test_404_envelope():
    with client() as c:
        response = c.get("/missing")
        assert response.status_code == 404
        assert response.json()["error"]["code"] == "HTTP_404"


def test_url_escapes_and_hides_secret():
    # Test-only fixture, not a deployed credential.
    s = Settings(postgres_password="test-only:@/")
    url = s.database_url()
    assert url is not None and url.password == "test-only:@/"
    assert "test-only" not in str(url)


def test_405_preserves_allow_header():
    with client() as c:
        response = c.post('/health')
        assert response.status_code == 405
        assert 'GET' in response.headers['Allow']
        assert response.json()['error']['code'] == 'HTTP_405'
        assert response.json()['error']['request_id'] == response.headers['X-Request-ID']
