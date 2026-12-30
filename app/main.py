from fastapi import FastAPI
from app.db.database import Base, engine
from app.db import models  # noqa: F401 - ensures models are registered
from app.modules.auth.router import router as auth_router
Base.metadata.create_all(bind=engine)

app = FastAPI(title="IT Support RAG Assistant")

app.include_router(auth_router)

@app.get("/health")
def health_check():
    return {"status": "ok"}