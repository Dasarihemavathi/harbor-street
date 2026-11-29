import os
import secrets
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Header, HTTPException
from fastapi.staticfiles import StaticFiles

from . import database
from .schemas import MessageIn

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"


@asynccontextmanager
async def lifespan(app: FastAPI):
    database.init_db()
    yield


app = FastAPI(title="Harbor Street Studio", lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/contact")
def contact(msg: MessageIn):
    if msg.website:
        return {"message": "Thanks."}
    database.save_message(msg.name, msg.email, msg.message)
    return {"message": "Thanks."}


@app.get("/messages")
def messages(x_api_key: str = Header(default="")):
    expected = os.environ.get("ADMIN_KEY", "")
    if not expected or not secrets.compare_digest(
        x_api_key.encode(), expected.encode()
    ):
        raise HTTPException(status_code=401, detail="Unauthorized")
    return database.list_messages()


app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")