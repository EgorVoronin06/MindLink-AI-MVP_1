from fastapi import APIRouter

from app.schemas.crisis_request import CrisisRequest

router = APIRouter()


@router.post("/help")
async def crisis_help(payload: CrisisRequest):
    # Simple keyword-based crisis response placeholder
    urgent = "помощь" in payload.message.lower()
    return {
        "urgent": urgent,
        "message": "Мы с вами. Переключаем на кризисного бота.",
        "diagnosis_hint": payload.context or "стресс",
    }


