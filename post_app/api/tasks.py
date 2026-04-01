from typing import List

from fastapi import APIRouter, Depends, UploadFile, File

from adapters.storage.base import StorageAdapter
from core.adapters import get_storage
from core.database import engine
from schemas import (
    TaskCreateSchema,
    TaskInfoSchema,
    CommentCreateSchema,
    CommentInfoSchema,
)
from services import TaskService


router = APIRouter(prefix="/v1/tasks", tags=["tasks"])


@router.post("/", response_model=TaskInfoSchema, status_code=201)
async def create_task(
    task: TaskCreateSchema,
    service: TaskService = Depends(TaskService),
) -> TaskInfoSchema:
    return await service.create_task(task.title, task.description, task.owner_id)


@router.post("/{task_id}/comments", response_model=CommentInfoSchema, status_code=201)
async def create_comment_for_task(
    task_id: int,
    comment: CommentCreateSchema,
    service: TaskService = Depends(TaskService),
) -> CommentInfoSchema:
    return await service.add_comment_to_task(task_id=task_id, owner_id=comment.owner_id, text=comment.text)


@router.get("/{task_id}/comments", response_model=List[CommentInfoSchema])
async def get_comments_for_task(
    task_id: int,
    service: TaskService = Depends(TaskService),
) -> List[CommentInfoSchema]:
    return await service.get_task_comments(task_id)


@router.post("/{task_id}/upload-avatar")
async def upload_task_avatar(
    task_id: int,
    file: UploadFile = File(...),
    storage: StorageAdapter = Depends(get_storage),
    service: TaskService = Depends(TaskService),
):
    # Убедимся, что задача существует
    await service.get_task(task_id)

    content = await file.read()
    ext = file.filename.split(".")[-1] if file.filename else "bin"
    key = f"tasks/{task_id}/avatar.{ext}"
    url = await storage.upload(content, key, file.content_type or "application/octet-stream")
    return {"url": url}
