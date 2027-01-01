from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from . import db
from .routers import username, peru

app = FastAPI(title="OSINT Personal App", version="0.1.0")

@app.on_event("startup")
def _startup():
    db.init()

app.include_router(username.router)
app.include_router(peru.router)

FRONTEND = Path(__file__).resolve().parent.parent / "frontend"
if FRONTEND.exists():
    app.mount("/static", StaticFiles(directory=str(FRONTEND)), name="static")

    @app.get("/")
    def index():
        return FileResponse(FRONTEND / "index.html")