from pydantic import BaseModel


class ProgressUpdate(BaseModel):
    progress: int
