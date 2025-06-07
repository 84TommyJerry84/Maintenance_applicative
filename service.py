from typing import List
from models import Task
from storage import StorageBackend

class TaskService:
    def __init__(self, storage: StorageBackend):
        self.storage = storage
        self.tasks = self.storage.load_tasks()

    def add_task(self, description: str) -> Task:
        new_id = max([t.id for t in self.tasks], default=0) + 1
        new_task = Task(id=new_id, description=description)
        self.tasks = self.tasks + [new_task]
        self.storage.save_tasks(self.tasks)
        return new_task

    def remove_task(self, task_id: int) -> bool:
        new_tasks = [t for t in self.tasks if t.id != task_id]
        if len(new_tasks) == len(self.tasks):
            return False
        self.tasks = new_tasks
        self.storage.save_tasks(self.tasks)
        return True

    def list_tasks(self) -> List[Task]:
        return self.tasks

    def find_tasks(self, keyword: str) -> List[Task]:
        return list(filter(lambda t: keyword.lower() in t.description.lower(), self.tasks))
    
    #fonction pure
    def add_task_pure(tasks: List[Task], description: str) -> List[Task]:
        new_id = max([t.id for t in tasks], default=0) + 1
        return tasks + [Task(id=new_id, description=description)]

