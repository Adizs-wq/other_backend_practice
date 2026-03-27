from typing import List

from fastapi import APIRouter, Depends

from schemas import (
    TaskCreateSchema,
    TaskInfoSchema,
    CommentCreateSchema,
    CommentInfoSchema,
)
from services import TaskService


router = APIRouter(prefix="/v1/tasks", tags=["tasks"])


@router.post("/", response_model=TaskInfoSchema, status_code=201)
def create_task(
    task: TaskCreateSchema,
    service: TaskService = Depends(TaskService),
) -> TaskInfoSchema:
    return service.create_task(task.title, task.description, task.owner_id)


@router.post("/{task_id}/comments", response_model=CommentInfoSchema, status_code=201)
def create_comment_for_task(
    task_id: int,
    comment: CommentCreateSchema,
    service: TaskService = Depends(TaskService),
) -> CommentInfoSchema:
    return service.add_comment_to_task(task_id=task_id, owner_id=comment.owner_id, text=comment.text)


@router.get("/{task_id}/comments", response_model=List[CommentInfoSchema])
def get_comments_for_task(
    task_id: int,
    service: TaskService = Depends(TaskService),
) -> List[CommentInfoSchema]:
    return service.get_task_comments(task_id)
