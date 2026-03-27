from pydantic import BaseModel, Field


class TaskCreateSchema(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=10000)
    owner_id: int


class TaskInfoSchema(BaseModel):
    id: int
    title: str
    description: str | None = None
    owner_id: int
