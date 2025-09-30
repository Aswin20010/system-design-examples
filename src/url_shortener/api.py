from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
from typing import Optional
import hashlib
import os

app = FastAPI(title="URL Shortener (demo)")
STORE = {}   # demo in-memory; docs describe Redis/DB

class ShortenIn(BaseModel):
    url: HttpUrl
    alias: Optional[str] = None

class ShortenOut(BaseModel):
    code: str
    short_url: str

BASE = os.getenv("BASE_URL", "http://localhost:8100")

def gen_code(url: str) -> str:
    # ✅ ensure url is cast to string before hashing
    return hashlib.sha1(str(url).encode()).hexdigest()[:7]

@app.post("/shorten", response_model=ShortenOut)
def shorten(body: ShortenIn):
    code = body.alias or gen_code(body.url)
    STORE[code] = str(body.url)
    return ShortenOut(code=code, short_url=f"{BASE}/r/{code}")

@app.get("/r/{code}")
def redirect(code: str):
    if code not in STORE:
        raise HTTPException(status_code=404, detail="not found")
    return {"target": STORE[code]}  # demo: return target; prod: 302 redirect

@app.get("/")
def root():
    return {"status": "ok", "service": "url-shortener"}