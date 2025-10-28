from fastapi.testclient import TestClient

from app import app


client = TestClient(app)


def test_live():
    res = client.get("/api/health/live")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_ready():
    res = client.get("/api/health/ready")
    assert res.status_code == 200
    assert res.json()["status"] == "ready"


