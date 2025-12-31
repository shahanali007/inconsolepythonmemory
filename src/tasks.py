"""
Task class and in-memory storage for the Todo CLI application.
"""

import logging
from datetime import datetime
from typing import Optional
from dataclasses import dataclass, field
from enum import Enum

logger = logging.getLogger(__name__)


class TaskStatus(Enum):
    """Enum representing task completion status."""
    PENDING = "pending"
    COMPLETED = "completed"


@dataclass
class Task:
    """Represents a single todo task."""
    id: int
    title: str
    description: str = ""
    status: TaskStatus = TaskStatus.PENDING
    created_at: datetime = field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None

    def mark_completed(self) -> None:
        """Mark the task as completed."""
        self.status = TaskStatus.COMPLETED
        self.completed_at = datetime.now()
        logger.info(f"Task '{self.title}' marked as completed")

    def mark_pending(self) -> None:
        """Mark the task as pending."""
        self.status = TaskStatus.PENDING
        self.completed_at = None
        logger.info(f"Task '{self.title}' marked as pending")


class TaskStore:
    """In-memory task storage manager."""

    def __init__(self):
        self.tasks: dict[int, Task] = {}
        self._next_id: int = 1
        logger.info("TaskStore initialized")

    def add(self, title: str, description: str = "") -> Task:
        """
        Add a new task to storage.

        Args:
            title: The task title (required)
            description: Optional task description

        Returns:
            The created Task object
        """
        if not title or not title.strip():
            logger.error("Attempted to add task with empty title")
            raise ValueError("Task title cannot be empty")

        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip() if description else ""
        )
        self.tasks[self._next_id] = task
        self._next_id += 1
        logger.info(f"Added task: '{task.title}' (ID: {task.id})")
        return task

    def list(self) -> list[Task]:
        """
        List all tasks.

        Returns:
            List of all tasks sorted by creation time
        """
        tasks = sorted(self.tasks.values(), key=lambda t: t.created_at)
        logger.info(f"Listed {len(tasks)} tasks")
        return tasks

    def get(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The task ID to look up

        Returns:
            The Task object or None if not found
        """
        task = self.tasks.get(task_id)
        if task:
            logger.info(f"Retrieved task: '{task.title}' (ID: {task_id})")
        else:
            logger.warning(f"Task not found: ID {task_id}")
        return task

    def update(self, task_id: int, title: Optional[str] = None,
               description: Optional[str] = None) -> Optional[Task]:
        """
        Update a task's title and/or description.

        Args:
            task_id: The task ID to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            The updated Task or None if not found
        """
        task = self.get(task_id)
        if task is None:
            return None

        if title is not None:
            if not title.strip():
                logger.error("Attempted to update task with empty title")
                raise ValueError("Task title cannot be empty")
            old_title = task.title
            task.title = title.strip()
            logger.info(f"Updated task title: '{old_title}' -> '{task.title}'")

        if description is not None:
            task.description = description.strip()
            logger.info(f"Updated task description for: '{task.title}'")

        return task

    def delete(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The task ID to delete

        Returns:
            True if deleted, False if not found
        """
        task = self.tasks.pop(task_id, None)
        if task:
            logger.info(f"Deleted task: '{task.title}' (ID: {task_id})")
            return True
        logger.warning(f"Attempted to delete non-existent task: ID {task_id}")
        return False

    def mark(self, task_id: int, completed: bool) -> Optional[Task]:
        """
        Mark a task as completed or pending.

        Args:
            task_id: The task ID to mark
            completed: True to mark completed, False for pending

        Returns:
            The updated Task or None if not found
        """
        task = self.get(task_id)
        if task is None:
            return None

        if completed:
            task.mark_completed()
        else:
            task.mark_pending()

        return task
