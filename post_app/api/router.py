from fastapi import APIRouter, status, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import text

from api import auth_router, posts_router, tasks_router
from core.config import settings
from core.database import engine


common_router = APIRouter()

common_router.include_router(auth_router)
common_router.include_router(posts_router)
common_router.include_router(tasks_router)


@common_router.get("/")
async def root():
    return JSONResponse({"Hello": "World"}, status_code=status.HTTP_200_OK)


@common_router.get("/health")
async def health_check():
    # Проверяем подключение к БД
    try:
        async with engine.begin() as conn:
            await conn.execute(text("SELECT 1"))
        db_status = "ok"
    except Exception:
        db_status = "error"

    # Для MinIO достаточно проверить, что базовые настройки заданы
    s3_status = "ok" if settings.s3_url and settings.s3_bucket else "error"

    overall = db_status == "ok" and s3_status == "ok"

    return {
        "status": "ok" if overall else "degraded",
        "database": db_status,
        "minio": s3_status,
    }


@common_router.get("/info")
async def info():
    return {
        "version": settings.app_version,
        "environment": settings.environment,
    }


