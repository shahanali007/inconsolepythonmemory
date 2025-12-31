"""
Main interactive CLI menu for the Todo application.
"""

import logging
from .tasks import TaskStore, TaskStatus
from .utils import get_input, get_int_input, confirm_action, format_task_list

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)


def display_menu() -> None:
    """Display the main menu options."""
    print("\n" + "-" * 40)
    print("         MAIN MENU")
    print("-" * 40)
    print("  [1] Add Task")
    print("  [2] List Tasks")
    print("  [3] Update Task")
    print("  [4] Delete Task")
    print("  [5] Mark Complete/Incomplete")
    print("  [6] Exit")
    print("-" * 40)


def handle_add(store: TaskStore) -> None:
    """Handle adding a new task."""
    print("\n--- Add Task ---")
    title = get_input("Enter task title: ").strip()
    if not title:
        print("Error: Task title cannot be empty.")
        logger.warning("User attempted to add task with empty title")
        return

    description = get_input("Enter task description (optional): ").strip()

    try:
        task = store.add(title, description)
        print(f"\nTask added successfully!")
        print(f"  ID: {task.id}")
        print(f"  Title: {task.title}")
        print(f"  Status: {task.status.value}")
    except ValueError as e:
        print(f"Error: {e}")


def handle_list(store: TaskStore) -> None:
    """Handle listing all tasks."""
    print("\n--- List Tasks ---")
    tasks = store.list()
    print(format_task_list(tasks))


def handle_update(store: TaskStore) -> None:
    """Handle updating a task."""
    print("\n--- Update Task ---")
    task_id = get_int_input("Enter task ID to update: ")
    if task_id is None:
        return

    task = store.get(task_id)
    if task is None:
        print(f"Error: Task with ID {task_id} not found.")
        return

    print(f"  Current title: {task.title}")
    print(f"  Current description: {task.description}")

    new_title = get_input("Enter new title (leave empty to keep): ").strip()
    new_description = get_input("Enter new description (leave empty to keep): ").strip()

    try:
        updated = store.update(
            task_id,
            title=new_title if new_title else None,
            description=new_description if new_description else None
        )
        if updated:
            print("\nTask updated successfully!")
            logger.info(f"Task {task_id} updated by user")
    except ValueError as e:
        print(f"Error: {e}")


def handle_delete(store: TaskStore) -> None:
    """Handle deleting a task."""
    print("\n--- Delete Task ---")
    task_id = get_int_input("Enter task ID to delete: ")
    if task_id is None:
        return

    task = store.get(task_id)
    if task is None:
        print(f"Error: Task with ID {task_id} not found.")
        return

    if confirm_action(task.title):
        if store.delete(task_id):
            print("Task deleted successfully!")
            logger.info(f"Task {task_id} deleted by user")
        else:
            print("Error: Failed to delete task.")
    else:
        print("Deletion cancelled.")


def handle_mark(store: TaskStore) -> None:
    """Handle marking a task as complete or incomplete."""
    print("\n--- Mark Complete/Incomplete ---")
    task_id = get_int_input("Enter task ID: ")
    if task_id is None:
        return

    task = store.get(task_id)
    if task is None:
        print(f"Error: Task with ID {task_id} not found.")
        return

    print(f"  Current status: {task.status.value}")
    mark_choice = get_input("Mark as (c)omplete or (i)ncomplete: ").strip().lower()

    if mark_choice == 'c':
        if task.status == TaskStatus.COMPLETED:
            print(f"Task '{task.title}' is already completed.")
            return
        updated = store.mark(task_id, True)
        if updated:
            print(f"Task '{updated.title}' marked as completed!")
            logger.info(f"Task {task_id} marked complete by user")
    elif mark_choice == 'i':
        if task.status == TaskStatus.PENDING:
            print(f"Task '{task.title}' is already pending.")
            return
        updated = store.mark(task_id, False)
        if updated:
            print(f"Task '{updated.title}' marked as pending!")
            logger.info(f"Task {task_id} marked incomplete by user")
    else:
        print("Invalid choice. Please enter 'c' or 'i'.")


def main() -> None:
    """Main entry point for the CLI application."""
    store = TaskStore()

    print("\n" + "=" * 50)
    print("       WELCOME TO TODO CLI")
    print("=" * 50)
    logger.info("Application started")

    while True:
        display_menu()
        choice = get_input("Enter your choice: ").strip()

        if choice == '6':
            print("\nGoodbye! Thanks for using Todo CLI!")
            logger.info("Application exited")
            break

        handlers = {
            '1': lambda: handle_add(store),
            '2': lambda: handle_list(store),
            '3': lambda: handle_update(store),
            '4': lambda: handle_delete(store),
            '5': lambda: handle_mark(store),
        }

        handler = handlers.get(choice)
        if handler:
            handler()
        else:
            print(f"\nInvalid choice: '{choice}'. Please try again.")
            logger.warning(f"Invalid menu choice: {choice}")


if __name__ == "__main__":
    main()
