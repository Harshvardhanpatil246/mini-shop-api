from fastapi import FastAPI
from app.config import settings

app = FastAPI(title = "Mini Shop API")

@app.get("/health")
def health():
    return {"status": "working"}

