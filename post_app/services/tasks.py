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

    def create_task(self, title: str, description: str | None, owner_id: int) -> Task:
        return self.task_repository.create(title=title, description=description, owner_id=owner_id)

    def get_task(self, task_id: int) -> Task:
        task = self.task_repository.get_by_id(task_id)
        if task is None:
            raise TaskNotFoundException(task_id)
        return task

    def get_all_tasks(self) -> list[Task]:
        return self.task_repository.get_all()

    def add_comment_to_task(self, task_id: int, owner_id: int, text: str) -> Comment:
        task = self.get_task(task_id)
        # get_task поднимет исключение, если задача не найдена
        return self.comment_repository.create(text=text, task_id=task.id, owner_id=owner_id)

    def get_task_comments(self, task_id: int) -> list[Comment]:
        task = self.get_task(task_id)
        # get_task поднимет исключение, если задача не найдена
        return self.comment_repository.get_by_task_id(task.id)

    def get_comment(self, comment_id: int) -> Comment:
        comment = self.comment_repository.get_by_id(comment_id)
        if comment is None:
            raise CommentNotFoundException(comment_id)
        return comment
