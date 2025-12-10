import base64
from fastapi import APIRouter, HTTPException

from app.schemas.deepface_request import DeepFaceAnalyzeRequest
from app.services.deepface_service import deepface_service

router = APIRouter()


@router.post("/analyze")
async def analyze_face(payload: DeepFaceAnalyzeRequest):
    try:
        image_bytes = base64.b64decode(payload.image)
    except Exception as exc:  # pragma: no cover - simple guard
        raise HTTPException(status_code=400, detail="Invalid base64 image") from exc

    result = await deepface_service.analyze(image_bytes, location=payload.location)
    return result


