from fastapi import Depends

from models import Task, Comment
from repositories import TaskRepository, CommentRepository
from core.exceptions import TaskNotFoundException, CommentNotFoundException


class TaskService:
    def __init__(
        self,
        task_repository: TaskRepository = Depends(TaskRepository),
        comment_repository: CommentRepository = Depends(CommentRepository),
    ):
        self.task_repository = task_repository
        self.comment_repository = comment_repository

    async def create_task(self, title: str, description: str | None, owner_id: int) -> Task:
        return await self.task_repository.create(title=title, description=description, owner_id=owner_id)

    async def get_task(self, task_id: int) -> Task:
        task = await self.task_repository.get_by_id(task_id)
        if task is None:
            raise TaskNotFoundException(task_id)
        return task

    async def get_all_tasks(self) -> list[Task]:
        return await self.task_repository.get_all()

    async def add_comment_to_task(self, task_id: int, owner_id: int, text: str) -> Comment:
        task = await self.get_task(task_id)
        return await self.comment_repository.create(text=text, task_id=task.id, owner_id=owner_id)

    async def get_task_comments(self, task_id: int) -> list[Comment]:
        task = await self.get_task(task_id)
        return await self.comment_repository.get_by_task_id(task.id)

    async def get_comment(self, comment_id: int) -> Comment:
        comment = await self.comment_repository.get_by_id(comment_id)
        if comment is None:
            raise CommentNotFoundException(comment_id)
        return comment
