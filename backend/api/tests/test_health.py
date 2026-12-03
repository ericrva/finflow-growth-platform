from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["application"] == "FinFlow"
    assert data["version"] == "0.1.0"


def test_api_documentation():
    response = client.get("/docs")

    assert response.status_code == 200