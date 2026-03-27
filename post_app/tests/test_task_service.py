from services import TaskService


class FakeTaskRepository:
    def __init__(self):
        self.created_with = None

    def create(self, title: str, description: str | None, owner_id: int):
        self.created_with = (title, description, owner_id)
        # Возвращаем простой объект с нужными полями
        class FakeTask:
            def __init__(self, title, description, owner_id):
                self.id = 1
                self.title = title
                self.description = description
                self.owner_id = owner_id

        return FakeTask(title, description, owner_id)


class FakeCommentRepository:
    pass


def test_create_task_uses_repository():
    repo = FakeTaskRepository()
    service = TaskService(task_repository=repo, comment_repository=FakeCommentRepository())

    title = "Test task"
    description = "Test description"
    owner_id = 123

    task = service.create_task(title, description, owner_id)

    assert repo.created_with == (title, description, owner_id)
    assert task.title == title
    assert task.description == description
    assert task.owner_id == owner_id
