from models import Task
from typing import List
import datetime

def format_task_list(tasks: List[Task]) -> str:
    """
    Format a list of tasks for display in the CLI.

    Args:
        tasks (List[Task]): List of task objects to format

    Returns:
        str: Formatted string representation of the task list
    """
    if not tasks:
        return "No tasks found."

    formatted_tasks = []
    for task in tasks:
        status = "✓" if task.completed else "○"
        created_str = task.created_at.strftime('%Y-%m-%d %H:%M:%S')
        formatted_task = f"{task.id}. [{status}] {task.title}\n   Description: {task.description}\n   Created: {created_str}\n"
        formatted_tasks.append(formatted_task)

    return "\n".join(formatted_tasks)

def format_task(task: Task) -> str:
    """
    Format a single task for display in the CLI.

    Args:
        task (Task): Task object to format

    Returns:
        str: Formatted string representation of the task
    """
    if not task:
        return "Task not found."

    status = "Completed" if task.completed else "Pending"
    created_str = task.created_at.strftime('%Y-%m-%d %H:%M:%S')
    return f"ID: {task.id}\nTitle: {task.title}\nDescription: {task.description}\nStatus: {status}\nCreated: {created_str}"

def get_user_input(prompt: str) -> str:
    """
    Get input from the user with a prompt.

    Args:
        prompt (str): Prompt to display to the user

    Returns:
        str: User input as a string
    """
    return input(prompt).strip()

def print_menu():
    """
    Print the main menu options to the console.
    """
    print("\n" + "="*40)
    print("TODO APPLICATION - MAIN MENU")
    print("="*40)
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Task Completion")
    print("6. Exit")
    print("="*40)

def print_success(message: str):
    """
    Print a success message to the console.

    Args:
        message (str): Success message to display
    """
    print(f"\n✓ {message}")

def print_error(message: str):
    """
    Print an error message to the console.

    Args:
        message (str): Error message to display
    """
    print(f"\n✗ {message}")

def print_info(message: str):
    """
    Print an informational message to the console.

    Args:
        message (str): Informational message to display
    """
    print(f"\n{message}")