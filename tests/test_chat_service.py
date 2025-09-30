from fastapi.testclient import TestClient
from chat_service.api import app

def test_docs_loads():
    c = TestClient(app)
    resp = c.get("/docs")
    assert resp.status_code == 200
