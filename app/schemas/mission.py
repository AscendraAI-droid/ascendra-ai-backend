from pydantic import BaseModel


class MissionCreate(BaseModel):
    dream_id: int
    title: str
    description: str
