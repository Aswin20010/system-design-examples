from fastapi import FastAPI
from typing import List

app = FastAPI(title="Recommendation System (demo)")

POPULAR = ["sku_10","sku_11","sku_12","sku_13","sku_14"]
USER_PREF = {"u1": ["sku_2","sku_5","sku_8"]}

@app.get("/recommend", response_model=List[str])
def recommend(user_id: str, k: int = 5):
    return (USER_PREF.get(user_id, []) + POPULAR)[:k]

@app.get("/")
def root():
    return {"status": "ok", "service": "recommendation-system"}
