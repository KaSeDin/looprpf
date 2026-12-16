from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_health_check():
    """Verify the health endpoint returns its expected status and payload."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
