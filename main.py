"""Passport Kiosk Self-Service Check service (FastAPI). Forwards uploads to the on-premise FaceOnLive service."""
from pathlib import Path

import httpx
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.staticfiles import StaticFiles

from sdk_client import FaceClient

USE_CASE = "kiosk-passport"
client = FaceClient()
app = FastAPI(title="Passport Kiosk Self-Service Check")


@app.post("/api/verify")
async def verify(image: UploadFile = File(...)) -> dict:
    payload = await image.read()
    try:
        result = client.check(payload)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=501, detail=str(exc)) from exc
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=503, detail=f"SDK service unreachable: {exc}") from exc
    return {"use_case": USE_CASE, **result}


FRONTEND = Path(__file__).parent / "frontend"
if FRONTEND.exists():
    app.mount("/", StaticFiles(directory=FRONTEND, html=True), name="frontend")
