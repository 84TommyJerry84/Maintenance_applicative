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
