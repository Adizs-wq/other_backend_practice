from uuid import uuid4

from fastapi.testclient import TestClient

from main import app
from core.database import get_db
from models import User


client = TestClient(app)


def test_create_task(get_test_db):
    # Подменяем зависимость БД на тестовую сессию
    app.dependency_overrides[get_db] = lambda: get_test_db

    # Создаем уникального тестового пользователя, чтобы пройти FK owner_id -> users.id
    suffix = uuid4().hex
    user = User(
        username=f"testuser_{suffix}",
        email=f"test_{suffix}@example.com",
        hashed_password="dummy-hash",
    )
    get_test_db.add(user)
    get_test_db.commit()
    get_test_db.refresh(user)

    response = client.post(
        "/v1/tasks/",
        json={
            "title": "Test task",
            "description": "Test description",
            "owner_id": user.id,
        },
    )

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test task"
    assert data["description"] == "Test description"
    assert data["owner_id"] == user.id
