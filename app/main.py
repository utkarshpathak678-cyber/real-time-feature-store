from fastapi import FastAPI
from feature_store import get_feature

app = FastAPI()

@app.get("/feature/{entity_id}")
def fetch_feature(entity_id: str):
    return {"feature": get_feature(entity_id)}