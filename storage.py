import json
from abc import ABC, abstractmethod
from typing import List
from models import Task

class StorageBackend(ABC):
    @abstractmethod
    def load_tasks(self) -> List[Task]:
        pass

    @abstractmethod
    def save_tasks(self, tasks: List[Task]):
        pass

class JsonStorage(StorageBackend):
    def __init__(self, filename="tasks.json"):
        self.filename = filename

    def load_tasks(self) -> List[Task]:
        try:
            with open(self.filename, "r") as f:
                content = f.read().strip()
                if not content:
                    return []
                data = json.loads(content)
                return [Task(**task) for task in data]
        except FileNotFoundError:
                return []

    def save_tasks(self, tasks: List[Task]):
        with open(self.filename, "w") as f:
            json.dump([task.__dict__ for task in tasks], f, indent=2)

class MockStorage(StorageBackend):
    def __init__(self):
        self.tasks = []

    def load_tasks(self) -> List[Task]:
        return self.tasks.copy()

    def save_tasks(self, tasks: List[Task]):
        self.tasks = tasks.copy()

