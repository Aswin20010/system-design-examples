from fastapi.testclient import TestClient
from url_shortener.api import app

c = TestClient(app)

def test_shorten_and_get():
    r = c.post("/shorten", json={"url":"https://example.com"})
    assert r.status_code == 200
    code = r.json()["code"]
    r2 = c.get(f"/r/{code}")
    assert r2.status_code == 200
    assert r2.json()["target"].startswith("https://example.com")
