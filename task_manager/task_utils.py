from datetime import datetime

# Import validation functions
try:
    from task_manager.validation import (
        validate_task_title,
        validate_task_description,
        validate_due_date,
    )
except ImportError:
    from validation import (
        validate_task_title,
        validate_task_description,
        validate_due_date,
    )

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    if not validate_task_title(title):
        print("Invalid task title. Title cannot be empty.")
        return
    if not validate_task_description(description):
        print("Invalid task description. Description cannot be empty.")
        return
    if not validate_due_date(due_date):
        print("Invalid due date. Please use YYYY-MM-DD format.")
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task index.")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending_tasks = [task for task in tasks if not task.get("completed", False)]
    if not pending_tasks:
        print("No pending tasks.")
        return

    for i, task in enumerate(pending_tasks, start=1):
        print(f"{i}. {task['title']} - {task['description']} (Due: {task['due_date']})")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if not tasks:
        return 0.0

    completed_count = sum(1 for task in tasks if task.get("completed", False))
    progress = (completed_count / len(tasks)) * 100
    return progress