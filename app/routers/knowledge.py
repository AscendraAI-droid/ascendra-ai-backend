from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.database import get_db
from app.models import User, KnowledgeSource, Knowledge
from app.auth import get_current_user


router = APIRouter()


class KnowledgeSourceCreate(BaseModel):
    name: str
    author: str
    category: str


@router.post("/knowledge/sources", status_code=201)
def create_knowledge_source(
    source: KnowledgeSourceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_source = KnowledgeSource(
        name=source.name,
        author=source.author,
        category=source.category
    )

    db.add(new_source)
    db.commit()
    db.refresh(new_source)

    return new_source


class KnowledgeCreate(BaseModel):
    source_id: int
    category: str
    concept: str
    principle: str


@router.post("/knowledge", status_code=201)
def create_knowledge(
    knowledge: KnowledgeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_knowledge = Knowledge(
        source_id=knowledge.source_id,
        category=knowledge.category,
        concept=knowledge.concept,
        principle=knowledge.principle
    )

    db.add(new_knowledge)
    db.commit()
    db.refresh(new_knowledge)

    return new_knowledge