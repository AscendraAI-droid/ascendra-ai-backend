from sqlalchemy import Column, Integer, DateTime
from datetime import datetime
from app.database import Base


class Progress(Base):
    __tablename__ = "progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    dream_id = Column(Integer, nullable=False)
    progress = Column(Integer, default=0, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow)