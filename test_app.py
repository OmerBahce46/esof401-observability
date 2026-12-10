from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_warning():
    response = client.get("/warning")
    assert response.status_code == 200
    assert response.json()["status"] == "warning"

def test_error():
    response = client.get("/error")
    assert response.status_code == 500

def test_metrics():
    response = client.get("/metrics")
    assert response.status_code == 200
    assert "esof401_http_requests_total" in response.text