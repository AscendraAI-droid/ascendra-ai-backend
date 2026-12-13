from pydantic import BaseModel, Field


class DreamCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)


class DreamUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=200)


class MemoryCreate(BaseModel):
    content: str = Field(min_length=1, max_length=1000)


class ConversationCreate(BaseModel):
    pass


class ConversationResponse(BaseModel):
    id: int


class MessageCreate(BaseModel):
    content: str = Field(min_length=1, max_length=5000)


class MessageResponse(BaseModel):
    id: int
    conversation_id: int
    role: str
    content: str