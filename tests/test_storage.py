import os
import pytest
from storage import JsonStorage
from models import Task

def test_load_tasks_file_not_found(tmp_path):
    filename = tmp_path / "inexistant.json"
    storage = JsonStorage(str(filename))
    tasks = storage.load_tasks()
    assert tasks == []

def test_load_tasks_file_corrupt(tmp_path):
    filename = tmp_path / "corrupt.json"
    filename.write_text("{invalide: truc}")  # JSON malformé
    storage = JsonStorage(str(filename))
    with pytest.raises(Exception):
        storage.load_tasks()

def test_save_tasks_permission_denied(tmp_path):
    filename = tmp_path / "readonly.json"
    filename.write_text("[]")
    filename.chmod(0o444)  # lecture seule

    storage = JsonStorage(str(filename))
    with pytest.raises(PermissionError):
        storage.save_tasks([Task(id=1, description="test")])
def test_add_task_updates_file(tmp_path):
    from storage import JsonStorage
    from service import TaskService

    filename = tmp_path / "test_tasks.json"
    storage = JsonStorage(str(filename))
    service = TaskService(storage)

    
    service.add_task("Faire les courses")

    
    with open(filename, "r") as f:
        data = f.read()
        assert "Faire les courses" in data

        import json
        tasks = json.loads(data)
        assert isinstance(tasks, list)
        assert tasks[0]["description"] == "Faire les courses"
        assert tasks[0]["id"] == 1
def test_add_and_remove_task_file_sync(tmp_path):
    from storage import JsonStorage
    from service import TaskService
    import json

    filename = tmp_path / "test_tasks.json"
    storage = JsonStorage(str(filename))
    service = TaskService(storage)

    service.add_task("Tâche 1")
    service.add_task("Tâche 2")
    service.remove_task(1)

    with open(filename, "r") as f:
        tasks = json.load(f)
        assert len(tasks) == 1
        assert tasks[0]["description"] == "Tâche 2"
        assert tasks[0]["id"] == 2
def test_read_existing_file(tmp_path):
    import json
    from storage import JsonStorage
    from service import TaskService

    filename = tmp_path / "preset.json"
    
    content = [{"id": 1, "description": "Déjà là"}]
    with open(filename, "w") as f:
        json.dump(content, f)

    storage = JsonStorage(str(filename))
    service = TaskService(storage)
    tasks = service.list_tasks()
    assert len(tasks) == 1
    assert tasks[0].description == "Déjà là"
