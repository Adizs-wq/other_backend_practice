from api.auth import router as auth_router
from api.posts import router as posts_router
from api.tasks import router as tasks_router

__all__ = (
    auth_router,
    posts_router,
    tasks_router,
)