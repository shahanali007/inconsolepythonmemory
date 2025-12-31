"""
Helper utility functions for the Todo CLI application.
"""

import logging
from typing import Optional

logger = logging.getLogger(__name__)


def get_input(prompt: str) -> str:
    """
    Get user input with error handling.

    Args:
        prompt: The prompt to display

    Returns:
        User input string (empty string if interrupted)
    """
    try:
        return input(prompt)
    except (EOFError, KeyboardInterrupt):
        print("\n\nInput interrupted. Returning to menu...")
        return ""


def get_int_input(prompt: str) -> Optional[int]:
    """
    Get an integer input from the user.

    Args:
        prompt: The prompt to display

    Returns:
        Integer value or None if input is invalid/cancelled
    """
    value = get_input(prompt).strip()
    if not value:
        return None

    try:
        return int(value)
    except ValueError:
        print("Error: Please enter a valid number.")
        return None


def confirm_action(item_name: str) -> bool:
    """
    Ask user to confirm an action.

    Args:
        item_name: Name of the item being acted upon

    Returns:
        True if confirmed, False otherwise
    """
    response = get_input(f"Delete task '{item_name}'? (y/n): ").strip().lower()
    return response == 'y'


def format_task_list(tasks: list) -> str:
    """
    Format a list of tasks for display.

    Args:
        tasks: List of Task objects

    Returns:
        Formatted string representation
    """
    from .tasks import TaskStatus

    if not tasks:
        return "  No tasks found."

    lines = []
    for i, task in enumerate(tasks, 1):
        status_icon = "[x]" if task.status == TaskStatus.COMPLETED else "[ ]"
        lines.append(f"\n  {i}. {status_icon} {task.title}")
        if task.description:
            lines.append(f"     Description: {task.description}")
        lines.append(f"     ID: {task.id} | Status: {task.status.value}")

    return "".join(lines)
