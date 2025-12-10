from pydantic import BaseModel, Field


class CrisisRequest(BaseModel):
    message: str = Field(..., description="Сообщение пользователя")
    image: str | None = Field(default=None, description="Base64 image (optional)")
    context: str | None = Field(default=None, description="Context such as diagnosis hint")


