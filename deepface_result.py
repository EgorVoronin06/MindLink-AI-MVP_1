from sqlalchemy import Column, ForeignKey, Integer, JSON, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class DeepFaceResult(Base):
    __tablename__ = "deepface_results"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    location = Column(String, default="югра")
    diagnosis = Column(String)
    payload = Column(JSON)

    user = relationship("User")


