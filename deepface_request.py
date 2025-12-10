from pydantic import BaseModel, Field


class DeepFaceAnalyzeRequest(BaseModel):
    image: str = Field(..., description="Base64 encoded face image")
    location: str | None = Field(default="югра", description="User location")


