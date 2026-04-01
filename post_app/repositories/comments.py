from typing import List

from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from core.database import get_db
from models import Comment


class CommentRepository:
    def __init__(self, db: AsyncSession = Depends(get_db)):
        self.db = db

    async def create(self, text: str, task_id: int, owner_id: int) -> Comment:
        comment = Comment(text=text, task_id=task_id, owner_id=owner_id)
        self.db.add(comment)
        await self.db.commit()
        await self.db.refresh(comment)
        return comment

    async def get_by_task_id(self, task_id: int) -> List[Comment]:
        result = await self.db.execute(select(Comment).where(Comment.task_id == task_id))
        return list(result.scalars().all())

    async def get_by_id(self, comment_id: int) -> Comment | None:
        result = await self.db.execute(select(Comment).where(Comment.id == comment_id))
        return result.scalar_one_or_none()
