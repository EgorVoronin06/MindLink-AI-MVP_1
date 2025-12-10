from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class PsychoSession(Base):
    __tablename__ = "psycho_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String, default="open")
    notes = Column(String, nullable=True)

    user = relationship("User")


