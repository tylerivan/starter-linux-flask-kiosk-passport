"""Client for the on-premise face recognition service (port 8092)."""
import os

import httpx


class FaceClient:
    def __init__(self, base_url: str | None = None) -> None:
        self.base_url = base_url or os.environ.get("FACE_SDK_URL", "http://127.0.0.1:8092")

    def check(self, probe: bytes) -> dict:
        reference_path = os.environ.get("REFERENCE_IMAGE")
        if not reference_path:
            raise RuntimeError("Set REFERENCE_IMAGE to a reference photo path.")
        with open(reference_path, "rb") as fh:
            reference = fh.read()
        resp = httpx.post(
            f"{self.base_url}/api/v1/faces/compare",
            files={"image1": ("reference.jpg", reference, "image/jpeg"),
                   "image2": ("probe.jpg", probe, "image/jpeg")},
            timeout=30,
        )
        data = resp.json()
        # TODO: read the verdict from data["result"] and apply your threshold (see the Face Recognition API reference).
        return {"passed": bool(data.get("success")), "sdk": data}
