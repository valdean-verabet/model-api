from fastapi.testclient import TestClient
from app.main import app_instance

def test_health_check():
    client = TestClient(app_instance)
    resp = client.get("/health-check")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}
