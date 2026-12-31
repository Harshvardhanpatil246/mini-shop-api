from fastapi import FastAPI
from sqlalchemy import text

from app import models  # noqa: F401
from app.config import settings
from app.database import Base, DbSession, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name)


@app.get("/health")
def health(db: DbSession):
    db.execute(text("SELECT 1"))
    return {"status": "ok"}