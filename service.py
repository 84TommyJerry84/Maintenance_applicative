from typing import List
from models import Task

class TaskService:
    def __init__(self, storage):
        self.storage = storage
        self.tasks = self.storage.load_tasks()

    def add_task(self, description: str) -> Task:
        new_id = max([t.id for t in self.tasks], default=0) + 1
        task = Task(id=new_id, description=description)
        self.tasks.append(task)
        self.storage.save_tasks(self.tasks)
        return task

    def remove_task(self, task_id: int) -> bool:
        index = next((i for i, t in enumerate(self.tasks) if t.id == task_id), None)
        if index is not None:
            self.tasks.pop(index)
            self.storage.save_tasks(self.tasks)
            return True
        return False

    def list_tasks(self) -> List[Task]:
        return self.tasks

    def find_tasks(self, keyword: str) -> List[Task]:
        return [t for t in self.tasks if keyword.lower() in t.description.lower()]
