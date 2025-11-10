from fastapi import FastAPI
from .db import init_db
from .routers.visits import router as visits_router

app = FastAPI()

@app.on_event("startup")
def on_startup():
    init_db()

app.include_router(visits_router)

@app.get("/")
def health():
    return {"status": "ok"}
