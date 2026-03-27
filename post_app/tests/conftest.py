from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import pytest


@pytest.fixture
def get_test_db():
    # Используем ту же тестовую БД, что и в auth-проекте
    engine = create_engine("postgresql://postgres:taskpass@localhost:5432/test_database")
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
