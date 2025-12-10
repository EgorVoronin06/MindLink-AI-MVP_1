from fastapi import APIRouter

router = APIRouter()


@router.get("/yugra/polar-night")
async def polar_night_content():
    return {
        "region": "югра",
        "topic": "полярная ночь",
        "tips": [
            "Светотерапия 20 минут утром",
            "Теплый график сна и короткие прогулки",
            "Микропрактики дыхания перед сном",
        ],
    }


