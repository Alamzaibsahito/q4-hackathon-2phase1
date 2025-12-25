from task_manager import TaskManager
from utils import print_menu, get_user_input, format_task_list, print_success, print_error
from typing import Optional

def main():
    """
    Main entry point of the application.
    Initializes the task manager and runs the interactive CLI menu.
    """
    task_manager = TaskManager()

    while True:
        print_menu()
        choice = get_user_input("Enter your choice (1-6): ")

        if choice == "1":
            add_task_ui(task_manager)
        elif choice == "2":
            list_tasks_ui(task_manager)
        elif choice == "3":
            update_task_ui(task_manager)
        elif choice == "4":
            delete_task_ui(task_manager)
        elif choice == "5":
            toggle_task_ui(task_manager)
        elif choice == "6":
            print("\nThank you for using the Todo Application. Goodbye!")
            break
        else:
            print_error("Invalid choice. Please enter a number between 1-6.")

def add_task_ui(task_manager: TaskManager):
    """
    UI for adding a new task.

    Args:
        task_manager (TaskManager): The task manager instance
    """
    print("\n--- ADD TASK ---")
    title = get_user_input("Enter task title: ")

    if not title:
        print_error("Task title cannot be empty.")
        return

    description = get_user_input("Enter task description (optional): ")

    try:
        task = task_manager.add_task(title, description)
        print_success(f"Task '{task.title}' added successfully with ID {task.id}")
    except ValueError as e:
        print_error(str(e))

def list_tasks_ui(task_manager: TaskManager):
    """
    UI for listing all tasks.

    Args:
        task_manager (TaskManager): The task manager instance
    """
    print("\n--- TASK LIST ---")
    tasks = task_manager.list_tasks()

    if tasks:
        formatted_tasks = format_task_list(tasks)
        print(formatted_tasks)
    else:
        print("No tasks available. Your list is empty!")

def update_task_ui(task_manager: TaskManager):
    """
    UI for updating an existing task.

    Args:
        task_manager (TaskManager): The task manager instance
    """
    print("\n--- UPDATE TASK ---")
    list_tasks_ui(task_manager)  # Show current tasks first

    task_id_input = get_user_input("Enter the ID of the task to update: ")

    try:
        task_id = int(task_id_input)
    except ValueError:
        print_error("Invalid task ID. Please enter a number.")
        return

    # Check if task exists
    task = task_manager.get_task_by_id(task_id)
    if not task:
        print_error(f"Task with ID {task_id} does not exist.")
        return

    print(f"Current task: {task.title}")
    new_title = get_user_input(f"Enter new title (current: '{task.title}', press Enter to keep current): ")
    new_description = get_user_input(f"Enter new description (current: '{task.description}', press Enter to keep current): ")

    # If user pressed Enter without typing anything, keep the current values
    if new_title == "":
        new_title = None
    else:
        new_title = new_title.strip()

    if new_description == "":
        new_description = None
    else:
        new_description = new_description.strip()

    try:
        updated_task = task_manager.update_task(task_id, new_title, new_description)
        if updated_task:
            print_success(f"Task with ID {task_id} updated successfully.")
        else:
            print_error(f"Failed to update task with ID {task_id}.")
    except ValueError as e:
        print_error(str(e))

def delete_task_ui(task_manager: TaskManager):
    """
    UI for deleting a task.

    Args:
        task_manager (TaskManager): The task manager instance
    """
    print("\n--- DELETE TASK ---")
    list_tasks_ui(task_manager)  # Show current tasks first

    task_id_input = get_user_input("Enter the ID of the task to delete: ")

    try:
        task_id = int(task_id_input)
    except ValueError:
        print_error("Invalid task ID. Please enter a number.")
        return

    confirmation = get_user_input(f"Are you sure you want to delete task {task_id}? (y/N): ")

    if confirmation.lower() in ['y', 'yes']:
        success = task_manager.delete_task(task_id)
        if success:
            print_success(f"Task with ID {task_id} deleted successfully.")
        else:
            print_error(f"Task with ID {task_id} does not exist.")
    else:
        print("Deletion cancelled.")

def toggle_task_ui(task_manager: TaskManager):
    """
    UI for toggling task completion status.

    Args:
        task_manager (TaskManager): The task manager instance
    """
    print("\n--- TOGGLE TASK COMPLETION ---")
    list_tasks_ui(task_manager)  # Show current tasks first

    task_id_input = get_user_input("Enter the ID of the task to toggle: ")

    try:
        task_id = int(task_id_input)
    except ValueError:
        print_error("Invalid task ID. Please enter a number.")
        return

    task = task_manager.toggle_complete(task_id)
    if task:
        status = "completed" if task.completed else "incomplete"
        print_success(f"Task with ID {task_id} marked as {status}.")
    else:
        print_error(f"Task with ID {task_id} does not exist.")

if __name__ == "__main__":
    main()