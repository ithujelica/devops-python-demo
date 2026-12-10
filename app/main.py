import os
import socket
from datetime import datetime, timezone

from fastapi import FastAPI

app = FastAPI(title="DevOps Demo App", version=os.getenv("APP_VERSION", "dev"))


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/readyz")
def readyz():
    return {"status": "ready"}


@app.get("/")
def root():
    return {
        "message": "Hello from DevOps demo app",
        "version": os.getenv("APP_VERSION", "dev"),
        "hostname": socket.gethostname(),
        "time": datetime.now(timezone.utc).isoformat(),
    }