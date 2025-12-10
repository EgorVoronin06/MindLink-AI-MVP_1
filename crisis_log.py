from sqlalchemy import Column, Integer, String

from app.core.database import Base


class CrisisLog(Base):
    __tablename__ = "crisis_logs"

    id = Column(Integer, primary_key=True, index=True)
    message = Column(String, nullable=False)
    status = Column(String, default="new")
    diagnosis_hint = Column(String, default="стресс")


