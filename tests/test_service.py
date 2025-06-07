import pytest
from models import Task
from service import TaskService
from storage import MockStorage

def test_add_task():
    service = TaskService(MockStorage())
    task = service.add_task("Test unitaire")
    assert task.id == 1
    assert task.description == "Test unitaire"
    assert service.list_tasks() == [task]

def test_remove_task_success():
    service = TaskService(MockStorage())
    t1 = service.add_task("Tâche 1")
    t2 = service.add_task("Tâche 2")
    assert service.remove_task(t1.id) is True
    assert service.list_tasks() == [t2]

def test_find_tasks():
    service = TaskService(MockStorage())
    t1 = service.add_task("Faire les courses")
    t2 = service.add_task("Faire du sport")
    t3 = service.add_task("Lire un livre")
    results = service.find_tasks("faire")
    assert t1 in results
    assert t2 in results
    assert t3 not in results

def test_list_tasks():
    service = TaskService(MockStorage())
    tasks = [service.add_task(f"Tâche {i}") for i in range(3)]
    assert service.list_tasks() == tasks

#autres tests
def test_remove_task_inexistant():
    service = TaskService(MockStorage())
    service.add_task("Tâche existante")
    result = service.remove_task(999)  # ID n'existe pas
    assert result is False
    assert len(service.list_tasks()) == 1

def test_find_tasks_empty():
    service = TaskService(MockStorage())
    assert service.find_tasks("foo") == []

def test_add_task_empty_description():
    service = TaskService(MockStorage())
    task = service.add_task("")
    assert task.description == ""
    assert task in service.list_tasks()
