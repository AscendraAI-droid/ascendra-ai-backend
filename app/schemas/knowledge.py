from pydantic import BaseModel


class KnowledgeCreate(BaseModel):
    source_id: int
    category: str
    concept: str
    principle: str


class KnowledgeSearch(BaseModel):
    question: str