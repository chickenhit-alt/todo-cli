# todo-cli

A simple command-line to-do list manager written in Python.

## Usage

```bash
python todo.py add <task>     # Add a new task
python todo.py list           # List all tasks
python todo.py done <id>      # Mark a task as done
python todo.py remove <id>    # Remove a task
python todo.py clear          # Remove all tasks
```

## Example

```bash
$ python todo.py add Buy groceries
Added: Buy groceries

$ python todo.py add Write README
Added: Write README

$ python todo.py list
[ ] 1. Buy groceries
[ ] 2. Write README

$ python todo.py done 1
Done: Buy groceries

$ python todo.py list
[x] 1. Buy groceries
[ ] 2. Write README
```

## Running Tests

```bash
python -m unittest test_todo.py
```

## Requirements

- Python 3.7+
- No external dependencies
