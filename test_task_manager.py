import unittest

from task_manager import TaskManager


class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.manager = TaskManager()

    def test_add_task_returns_task(self):
        task = self.manager.add_task("Prepare deployment")
        self.assertEqual(task["id"], 1)
        self.assertEqual(task["title"], "Prepare deployment")
        self.assertFalse(task["completed"])

    def test_add_task_rejects_empty_title(self):
        with self.assertRaises(ValueError):
            self.manager.add_task("   ")

    def test_list_tasks_returns_all_tasks(self):
        self.manager.add_task("Write tests")
        self.manager.add_task("Review pull request")
        self.assertEqual(len(self.manager.list_tasks()), 2)

    def test_complete_task(self):
        task = self.manager.add_task("Deploy application")
        completed = self.manager.complete_task(task["id"])
        self.assertTrue(completed["completed"])

    def test_complete_unknown_task_raises_key_error(self):
        with self.assertRaises(KeyError):
            self.manager.complete_task(999)

    def test_delete_task(self):
        task = self.manager.add_task("Remove temporary file")
        self.manager.delete_task(task["id"])
        self.assertEqual(self.manager.list_tasks(), [])


if __name__ == "__main__":
    unittest.main()
