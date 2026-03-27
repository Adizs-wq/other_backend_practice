from typing import List

from fastapi import Depends
from sqlalchemy.orm import Session

from core.database import get_db
from models import Task


class TaskRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def create(self, title: str, description: str | None, owner_id: int) -> Task:
        task = Task(title=title, description=description, owner_id=owner_id)
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def get_by_id(self, task_id: int) -> Task | None:
        return self.db.query(Task).filter(Task.id == task_id).first()

    def get_all(self) -> List[Task]:
        return self.db.query(Task).all()
