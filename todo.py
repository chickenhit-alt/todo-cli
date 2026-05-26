import json
import os
import sys

DATA_FILE = os.path.join(os.path.dirname(__file__), "todos.json")


def load_todos():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_todos(todos):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


def add_todo(text):
    todos = load_todos()
    todo = {"id": len(todos) + 1, "text": text, "done": False}
    todos.append(todo)
    save_todos(todos)
    print(f"Added: {text}")


def list_todos():
    todos = load_todos()
    if not todos:
        print("No todos yet. Add one with: python todo.py add <task>")
        return
    for todo in todos:
        status = "x" if todo["done"] else " "
        print(f"[{status}] {todo['id']}. {todo['text']}")


def done_todo(todo_id):
    todos = load_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            todo["done"] = True
            save_todos(todos)
            print(f"Done: {todo['text']}")
            return
    print(f"No todo with id {todo_id}")


def remove_todo(todo_id):
    todos = load_todos()
    new_todos = [t for t in todos if t["id"] != todo_id]
    if len(new_todos) == len(todos):
        print(f"No todo with id {todo_id}")
        return
    save_todos(new_todos)
    print(f"Removed todo #{todo_id}")


def clear_todos():
    save_todos([])
    print("All todos cleared.")


def print_help():
    print("Usage:")
    print("  python todo.py add <task>   - Add a new task")
    print("  python todo.py list         - List all tasks")
    print("  python todo.py done <id>    - Mark a task as done")
    print("  python todo.py remove <id>  - Remove a task")
    print("  python todo.py clear        - Remove all tasks")


def main():
    if len(sys.argv) < 2:
        print_help()
        return

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Usage: python todo.py add <task>")
            return
        add_todo(" ".join(sys.argv[2:]))
    elif command == "list":
        list_todos()
    elif command == "done":
        if len(sys.argv) < 3:
            print("Usage: python todo.py done <id>")
            return
        done_todo(int(sys.argv[2]))
    elif command == "remove":
        if len(sys.argv) < 3:
            print("Usage: python todo.py remove <id>")
            return
        remove_todo(int(sys.argv[2]))
    elif command == "clear":
        clear_todos()
    else:
        print(f"Unknown command: {command}")
        print_help()


if __name__ == "__main__":
    main()
