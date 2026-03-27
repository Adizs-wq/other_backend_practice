from pydantic import BaseModel, Field


class CommentCreateSchema(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
    owner_id: int


class CommentInfoSchema(BaseModel):
    id: int
    text: str
    task_id: int
    owner_id: int
