"""
In-memory CLI Todo Application
A simple interactive todo list manager stored only in memory.

================================================================================
EXAMPLE USER SESSION
================================================================================

========================================
       WELCOME TO TODO CLI
========================================

----------------------------------------
         MAIN MENU
----------------------------------------
  [1] Add Task
  [2] List Tasks
  [3] Update Task
  [4] Delete Task
  [5] Mark Complete/Incomplete
  [6] Exit
----------------------------------------
Enter your choice: 1

--- Add Task ---
Enter task title: Buy groceries
Enter task description (optional): Milk, eggs, bread

Task added successfully!
  ID: 1
  Title: Buy groceries
  Status: pending

----------------------------------------
         MAIN MENU
----------------------------------------
  [1] Add Task
  [2] List Tasks
  [3] Update Task
  [4] Delete Task
  [5] Mark Complete/Incomplete
  [6] Exit
----------------------------------------
Enter your choice: 2

--- List Tasks ---

  1. [ ] Buy groceries
     Description: Milk, eggs, bread
     ID: 1 | Status: pending

----------------------------------------
         MAIN MENU
----------------------------------------
  [1] Add Task
  [2] List Tasks
  [3] Update Task
  [4] Delete Task
  [5] Mark Complete/Incomplete
  [6] Exit
----------------------------------------
Enter your choice: 5

--- Mark Complete/Incomplete ---
Enter task ID: 1
  Current status: pending
Mark as (c)omplete or (i)ncomplete: c

Task 'Buy groceries' marked as completed!

----------------------------------------
         MAIN MENU
----------------------------------------
  [1] Add Task
  [2] List Tasks
  [3] Update Task
  [4] Delete Task
  [5] Mark Complete/Incomplete
  [6] Exit
----------------------------------------
Enter your choice: 6

Goodbye! Thanks for using Todo CLI!

================================================================================
"""

from src.cli import main

if __name__ == "__main__":
    main()
