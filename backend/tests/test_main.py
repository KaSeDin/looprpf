from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_health_check():
    """Verify the health endpoint returns its expected status and payload."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_protected_check():
    """Verify the protected endpoint returns its expected status and payload."""
    response = client.get("/protected")

    assert response.status_code == 401
    assert response.json() == {"detail": "Not authenticated"}
