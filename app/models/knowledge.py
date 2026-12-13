from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base


class KnowledgeSource(Base):
    __tablename__ = "knowledge_sources"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    author = Column(String(200), nullable=False)
    category = Column(String(100), nullable=False)


class Knowledge(Base):
    __tablename__ = "knowledge"

    id = Column(Integer, primary_key=True, index=True)
    source_id = Column(Integer, ForeignKey("knowledge_sources.id"), nullable=False)
    category = Column(String(100), nullable=False)
    concept = Column(String(500), nullable=False)
    principle = Column(String(1000), nullable=False)