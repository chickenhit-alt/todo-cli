import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import todo


class TestTodo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(suffix=".json", delete=False)
        self.tmp.close()
        todo.DATA_FILE = self.tmp.name
        with open(todo.DATA_FILE, "w") as f:
            json.dump([], f)

    def tearDown(self):
        os.unlink(self.tmp.name)

    def test_add_todo(self):
        todo.add_todo("Buy milk")
        todos = todo.load_todos()
        self.assertEqual(len(todos), 1)
        self.assertEqual(todos[0]["text"], "Buy milk")
        self.assertFalse(todos[0]["done"])

    def test_list_empty(self, capsys=None):
        todos = todo.load_todos()
        self.assertEqual(todos, [])

    def test_done_todo(self):
        todo.add_todo("Write tests")
        todo.done_todo(1)
        todos = todo.load_todos()
        self.assertTrue(todos[0]["done"])

    def test_remove_todo(self):
        todo.add_todo("Task A")
        todo.add_todo("Task B")
        todo.remove_todo(1)
        todos = todo.load_todos()
        self.assertEqual(len(todos), 1)
        self.assertEqual(todos[0]["text"], "Task B")

    def test_done_invalid_id(self):
        todo.add_todo("Only task")
        todo.done_todo(99)
        todos = todo.load_todos()
        self.assertFalse(todos[0]["done"])

    def test_multiple_todos(self):
        todo.add_todo("First")
        todo.add_todo("Second")
        todo.add_todo("Third")
        todos = todo.load_todos()
        self.assertEqual(len(todos), 3)
        self.assertEqual(todos[2]["id"], 3)

    def test_clear_todos(self):
        todo.add_todo("Task A")
        todo.add_todo("Task B")
        todo.clear_todos()
        todos = todo.load_todos()
        self.assertEqual(todos, [])


if __name__ == "__main__":
    unittest.main()
