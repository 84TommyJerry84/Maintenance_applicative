import argparse
from storage import JsonStorage
from service import TaskService

def main():
    parser = argparse.ArgumentParser(description="Task manager")
    service = TaskService(JsonStorage())
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("description")

    remove_parser = subparsers.add_parser("remove")
    remove_parser.add_argument("id", type=int)

    subparsers.add_parser("list")
    find_parser = subparsers.add_parser("find")
    find_parser.add_argument("keyword")

    args = parser.parse_args()
    service = TaskService(JsonStorage())

    if args.command == "add":
        task = service.add_task(args.description)
        print(f"Added task {task.id}: {task.description}")
    elif args.command == "remove":
        if service.remove_task(args.id):
            print(f"Removed task {args.id}")
        else:
            print(f"Task {args.id} not found.")
    elif args.command == "list":
        for line in map(lambda t: f"{t.id}: {t.description}", service.list_tasks()):
            print(line)
    elif args.command == "find":
        for line in map(lambda t: f"{t.id}: {t.description}", service.find_tasks(args.keyword)):
            print(line)


if __name__ == "__main__":
    main()
