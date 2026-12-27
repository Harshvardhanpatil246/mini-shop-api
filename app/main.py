from fastapi import FastAPI

app = FastAPI(title = "Mini Shop API")

@app.get("/health")
def health():
    return {"status": "working"}

