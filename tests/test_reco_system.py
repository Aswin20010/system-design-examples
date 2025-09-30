from fastapi.testclient import TestClient
from reco_system.api import app

def test_recommend_default():
    c = TestClient(app)
    r = c.get("/recommend", params={"user_id":"uX"})
    assert r.status_code == 200
    assert len(r.json()) > 0
