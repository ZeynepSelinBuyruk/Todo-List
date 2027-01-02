import os
import tempfile
import unittest
from unittest.mock import patch

import todo


def run(function, toDoList, *answers):
    """Runs a menu function with the given answers and returns what it printed."""
    with patch("builtins.input", side_effect=answers), patch("builtins.print") as printed:
        function(toDoList)
    return [call.args[0] for call in printed.call_args_list]


class ToDoTest(unittest.TestCase):
    def setUp(self):
        self.tasks = []
        run(todo.addTask, self.tasks, "Buy milk", "")
        run(todo.addTask, self.tasks, "Read a book", "2")

    def titles(self):
        return [task["title"] for task in self.tasks]

    def test_add(self):
        self.assertEqual(self.titles(), ["Buy milk", "Read a book"])

    def test_empty_task_is_not_added(self):
        run(todo.addTask, self.tasks, "   ")
        self.assertEqual(len(self.tasks), 2)

    def test_complete(self):
        run(todo.completeTask, self.tasks, "2")
        self.assertEqual(run(todo.viewTasks, self.tasks)[1:], ["1. [ ] Buy milk (normal)", "2. [x] Read a book (normal)"])

    def test_important_tasks_come_first_and_finished_ones_last(self):
        run(todo.addTask, self.tasks, "Rest", "3")
        run(todo.addTask, self.tasks, "Pay the bill", "1")
        self.assertEqual(self.titles(), ["Pay the bill", "Buy milk", "Read a book", "Rest"])
        run(todo.completeTask, self.tasks, "1")
        self.assertEqual(self.titles(), ["Buy milk", "Read a book", "Rest", "Pay the bill"])

    def test_edit(self):
        run(todo.editTask, self.tasks, "1", "Buy oat milk")
        run(todo.editTask, self.tasks, "2", " ")
        self.assertEqual(self.titles(), ["Buy oat milk", "Read a book"])

    def test_remove(self):
        run(todo.removeTask, self.tasks, "1")
        self.assertEqual(self.titles(), ["Read a book"])

    def test_wrong_number_changes_nothing(self):
        for number in ["0", "3", "-1", "abc", ""]:
            with self.subTest(number):
                run(todo.removeTask, self.tasks, number)
                self.assertEqual(len(self.tasks), 2)

    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as folder:
            fileName = os.path.join(folder, "tasks.json")
            self.assertEqual(todo.loadTasks(fileName), [])
            run(todo.addTask, self.tasks, "Çay al", "")
            todo.saveTasks(self.tasks, fileName)
            self.assertEqual(todo.loadTasks(fileName), self.tasks)


    def test_damaged_file_is_kept(self):
        with tempfile.TemporaryDirectory() as folder, patch("builtins.print"):
            fileName = os.path.join(folder, "tasks.json")
            with open(fileName, "w", encoding="utf-8") as file:
                file.write('[{"title": "Buy')
            self.assertEqual(todo.loadTasks(fileName), [])
            self.assertEqual(os.listdir(folder), ["tasks.json.damaged"])


    def test_finished_task_can_be_reopened(self):
        run(todo.completeTask, self.tasks, "1")
        self.assertEqual(self.titles(), ["Read a book", "Buy milk"])
        self.assertEqual(run(todo.completeTask, self.tasks, "2")[-1], "Task marked as not done.")
        self.assertFalse(any(task["done"] for task in self.tasks))


if __name__ == "__main__":
    unittest.main()
