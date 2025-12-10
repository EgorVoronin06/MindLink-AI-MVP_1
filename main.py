from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import deepface, crisis, content


def create_app() -> FastAPI:
    app = FastAPI(title="MindLink AI - Yugra MVP", version="0.1.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(deepface.router, prefix="/api/v1/deepface", tags=["deepface"])
    app.include_router(crisis.router, prefix="/api/v1/crisis", tags=["crisis"])
    app.include_router(content.router, prefix="/api/v1/content", tags=["content"])

    @app.get("/health")
    async def health():
        return {"status": "ok"}

    return app


app = create_app()


