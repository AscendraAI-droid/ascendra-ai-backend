from pydantic import BaseModel, Field


class DreamCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)


class DreamUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=200)