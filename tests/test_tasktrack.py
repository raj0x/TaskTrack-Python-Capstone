import os
import sys
import unittest

PROJECT_FOLDER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_FOLDER)

from main import validate_task, next_task_id


class TaskTrackTests(unittest.TestCase):
    def setUp(self):
        self.task = {
            "Task ID": "1001",
            "Task Name": "Revise Python",
            "Category": "Study",
            "Priority": "High",
            "Status": "Completed",
            "Created Date": "2026-11-20",
            "Due Date": "2026-11-25",
            "Estimated Minutes": "60",
            "Completed On": "2026-11-22",
        }

    def test_valid_task(self):
        self.assertEqual(validate_task(self.task), [])

    def test_empty_name(self):
        task = self.task.copy()
        task["Task Name"] = ""
        self.assertIn("Task name cannot be empty.", validate_task(task))

    def test_invalid_priority(self):
        task = self.task.copy()
        task["Priority"] = "Urgent"
        self.assertIn("Choose Low, Medium or High for priority.", validate_task(task))

    def test_invalid_due_date(self):
        task = self.task.copy()
        task["Due Date"] = "25/11/2026"
        self.assertIn("Due date must use YYYY-MM-DD format.", validate_task(task))

    def test_zero_minutes(self):
        task = self.task.copy()
        task["Estimated Minutes"] = "0"
        self.assertIn("Estimated minutes must be greater than zero.", validate_task(task))

    def test_completed_task_needs_date(self):
        task = self.task.copy()
        task["Completed On"] = ""
        self.assertIn("A completed task needs a valid completion date.", validate_task(task))

    def test_due_date_before_created_date(self):
        task = self.task.copy()
        task["Due Date"] = "2026-11-19"
        self.assertIn("Due date cannot be before the created date.", validate_task(task))

    def test_next_id(self):
        self.assertEqual(next_task_id([{"Task ID": "1001"}, {"Task ID": "1008"}]), "1009")


if __name__ == "__main__":
    unittest.main()
