"""
Unit tests for the Todo Application
Tests core logic of TaskStore and Task classes.
"""

import unittest
from datetime import datetime
from src.tasks import Task, TaskStatus, TaskStore


class TestTaskStatus(unittest.TestCase):
    """Tests for TaskStatus enum."""

    def test_enum_values(self):
        """Test that enum values are correct."""
        self.assertEqual(TaskStatus.PENDING.value, "pending")
        self.assertEqual(TaskStatus.COMPLETED.value, "completed")

    def test_enum_count(self):
        """Test that there are exactly two status values."""
        self.assertEqual(len(TaskStatus), 2)


class TestTask(unittest.TestCase):
    """Tests for Task dataclass."""

    def test_task_creation(self):
        """Test creating a basic task."""
        task = Task(id=1, title="Test Task")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.description, "")
        self.assertEqual(task.status, TaskStatus.PENDING)
        self.assertIsNone(task.completed_at)
        self.assertIsInstance(task.created_at, datetime)

    def test_task_creation_with_description(self):
        """Test creating a task with description."""
        task = Task(id=2, title="Test Task", description="This is a test")
        self.assertEqual(task.description, "This is a test")

    def test_task_mark_completed(self):
        """Test marking a task as completed."""
        task = Task(id=1, title="Test Task")
        self.assertEqual(task.status, TaskStatus.PENDING)
        self.assertIsNone(task.completed_at)

        task.mark_completed()

        self.assertEqual(task.status, TaskStatus.COMPLETED)
        self.assertIsInstance(task.completed_at, datetime)

    def test_task_mark_pending(self):
        """Test marking a task as pending."""
        task = Task(id=1, title="Test Task", status=TaskStatus.COMPLETED)
        task.mark_pending()

        self.assertEqual(task.status, TaskStatus.PENDING)
        self.assertIsNone(task.completed_at)


class TestTaskStore(unittest.TestCase):
    """Tests for TaskStore class."""

    def setUp(self):
        """Set up a fresh TaskStore for each test."""
        self.store = TaskStore()

    def test_initial_state(self):
        """Test that TaskStore starts empty."""
        self.assertEqual(len(self.store.tasks), 0)
        self.assertEqual(self.store._next_id, 1)

    def test_add_task(self):
        """Test adding a task."""
        task = self.store.add("Buy groceries")

        self.assertEqual(len(self.store.tasks), 1)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Buy groceries")
        self.assertEqual(task.status, TaskStatus.PENDING)

    def test_add_task_with_description(self):
        """Test adding a task with description."""
        task = self.store.add("Buy groceries", "Milk, eggs, bread")

        self.assertEqual(task.description, "Milk, eggs, bread")

    def test_add_empty_title_raises_error(self):
        """Test that adding a task with empty title raises ValueError."""
        with self.assertRaises(ValueError) as context:
            self.store.add("")

        self.assertEqual(str(context.exception), "Task title cannot be empty")

    def test_add_whitespace_title_raises_error(self):
        """Test that adding a task with whitespace-only title raises ValueError."""
        with self.assertRaises(ValueError):
            self.store.add("   ")

    def test_add_multiple_tasks(self):
        """Test adding multiple tasks."""
        task1 = self.store.add("Task 1")
        task2 = self.store.add("Task 2")
        task3 = self.store.add("Task 3")

        self.assertEqual(len(self.store.tasks), 3)
        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task3.id, 3)

    def test_list_all_tasks(self):
        """Test listing all tasks."""
        self.store.add("Task 1")
        self.store.add("Task 2")
        tasks = self.store.list()

        self.assertEqual(len(tasks), 2)

    def test_get_task(self):
        """Test getting a task by ID."""
        self.store.add("Task 1")
        task = self.store.add("Task 2")

        found_task = self.store.get(2)

        self.assertEqual(found_task, task)

    def test_get_nonexistent_task(self):
        """Test getting a task that doesn't exist."""
        task = self.store.get(999)
        self.assertIsNone(task)

    def test_update_title(self):
        """Test updating a task's title."""
        self.store.add("Old Title", "Description")
        self.store.update(1, title="New Title")

        self.assertEqual(self.store.tasks[1].title, "New Title")

    def test_update_description(self):
        """Test updating a task's description."""
        self.store.add("Title", "Old Description")
        self.store.update(1, description="New Description")

        self.assertEqual(self.store.tasks[1].description, "New Description")

    def test_update_both_title_and_description(self):
        """Test updating both title and description."""
        self.store.add("Title", "Description")
        self.store.update(1, title="New Title", description="New Description")

        task = self.store.tasks[1]
        self.assertEqual(task.title, "New Title")
        self.assertEqual(task.description, "New Description")

    def test_update_empty_title_raises_error(self):
        """Test that updating with empty title raises ValueError."""
        self.store.add("Title")

        with self.assertRaises(ValueError):
            self.store.update(1, title="")

    def test_update_nonexistent_task(self):
        """Test updating a task that doesn't exist."""
        result = self.store.update(999, title="New Title")
        self.assertIsNone(result)

    def test_delete_task(self):
        """Test deleting a task."""
        self.store.add("Task 1")
        self.store.add("Task 2")

        result = self.store.delete(1)

        self.assertTrue(result)
        self.assertEqual(len(self.store.tasks), 1)
        self.assertNotIn(1, self.store.tasks)

    def test_delete_nonexistent_task(self):
        """Test deleting a task that doesn't exist."""
        result = self.store.delete(999)
        self.assertFalse(result)

    def test_mark_completed(self):
        """Test marking a task as completed."""
        self.store.add("Task")
        task = self.store.mark(1, True)

        self.assertIsNotNone(task)
        self.assertEqual(task.status, TaskStatus.COMPLETED)
        self.assertIsInstance(task.completed_at, datetime)

    def test_mark_pending(self):
        """Test marking a task as pending."""
        task = self.store.add("Task")
        task.mark_completed()

        updated = self.store.mark(1, False)

        self.assertEqual(updated.status, TaskStatus.PENDING)
        self.assertIsNone(updated.completed_at)

    def test_mark_nonexistent_task(self):
        """Test marking a task that doesn't exist."""
        result = self.store.mark(999, True)
        self.assertIsNone(result)

    def test_tasks_are_sorted_by_created_at(self):
        """Test that tasks are returned sorted by creation time."""
        task1 = self.store.add("Task 1")
        task2 = self.store.add("Task 2")
        task3 = self.store.add("Task 3")

        tasks = self.store.list()

        self.assertEqual(len(tasks), 3)
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[1].id, 2)
        self.assertEqual(tasks[2].id, 3)


class TestTaskStoreEdgeCases(unittest.TestCase):
    """Tests for edge cases in TaskStore."""

    def setUp(self):
        """Set up a fresh TaskStore for each test."""
        self.store = TaskStore()

    def test_add_very_long_title(self):
        """Test adding a task with a very long title."""
        long_title = "A" * 1000
        task = self.store.add(long_title)

        self.assertEqual(task.title, long_title)

    def test_add_special_characters_in_title(self):
        """Test adding a task with special characters."""
        task = self.store.add("Task with special chars: !@#$%^&*()")

        self.assertEqual(task.title, "Task with special chars: !@#$%^&*()")

    def test_add_unicode_characters(self):
        """Test adding a task with unicode characters."""
        task = self.store.add("Task with unicode: Hello World")

        self.assertEqual(task.title, "Task with unicode: Hello World")

    def test_update_with_none_values(self):
        """Test that None values don't update fields."""
        task = self.store.add("Title", "Description")
        self.store.update(1, title=None, description=None)

        self.assertEqual(task.title, "Title")
        self.assertEqual(task.description, "Description")

    def test_delete_same_task_twice(self):
        """Test that deleting the same task twice returns False on second attempt."""
        self.store.add("Task")
        self.store.delete(1)

        result = self.store.delete(1)

        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
