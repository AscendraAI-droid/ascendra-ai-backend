from pydantic import BaseModel


class KnowledgeSearchRequest(BaseModel):
    question: str


class CoachChatRequest(BaseModel):
    question: str
    conversation_id: int