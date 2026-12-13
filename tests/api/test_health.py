from fastapi.testclient import TestClient
from crypto_ingestion_platform.main import app

def test_health_returns_200():
    client = TestClient(app)
    response = client.get("/api/v1/health/")
    assert response.status_code == 200
    assert response.json() == {'message': 'OK'}
