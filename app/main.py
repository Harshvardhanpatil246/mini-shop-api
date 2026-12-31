from fastapi import FastAPI
from sqlalchemy import text
from datetime import UTC, datetime

from app.schema import UserCreate, UserRead

from app import models  # noqa: F401
from app.config import settings
from app.database import Base, DbSession, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name)

@app.get("/health")
def health(db: DbSession):
    db.execute(text("SELECT 1"))
    return {"status": "ok"}

@app.post("/demo/user", response_model=UserRead)
def demo_user(payload: UserCreate):
    return {
        "id": 1,
        "email": payload.email,
        "full_name": payload.full_name,
        "role": "customer",
        "created_at": datetime.now(UTC),
        "hashed_password": "THIS-MUST-NOT-LEAK",
    }