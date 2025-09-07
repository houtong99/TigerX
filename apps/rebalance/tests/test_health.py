from fastapi.testclient import TestClient
from tigerx_rebalance.app.main import app

def test_health():
    client = TestClient(app)
    r = client.get("/txr/api/v1/health")
    assert r.status_code == 200
    assert r.json().get("ok") is True
