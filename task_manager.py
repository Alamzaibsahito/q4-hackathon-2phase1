from models import Task
from datetime import datetime
from typing import List, Optional

class TaskManager:
    """
    Manages tasks in memory with CRUD operations.
    """
    def __init__(self):
        """Initialize the TaskManager with an empty list of tasks."""
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Create a new task with provided title and description.

        Args:
            title (str): The title of the task
            description (str): The description of the task (optional)

        Returns:
            Task: The newly created task object
        """
        # Validate inputs
        if not title or not title.strip():
            raise ValueError("Title is required and cannot be empty")

        task = Task(
            id=self.next_id,
            title=title.strip(),
            description=description.strip(),
            completed=False
        )
        self.tasks.append(task)
        self.next_id += 1
        return task

    def list_tasks(self) -> List[Task]:
        """
        Return all tasks in the in-memory storage.

        Returns:
            List[Task]: A list of all task objects
        """
        return self.tasks

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Optional[Task]:
        """
        Update an existing task with new information.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            Task: The updated task object if successful, None if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty")
            task.title = title.strip()

        if description is not None:
            task.description = description.strip()

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task from in-memory storage.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if task was found and deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        self.tasks.remove(task)
        return True

    def toggle_complete(self, task_id: int) -> Optional[Task]:
        """
        Toggle the completion status of a task.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            Task: The updated task object if successful, None if not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        task.toggle_completion()
        return task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find a task by its ID.

        Args:
            task_id (int): The ID of the task to find

        Returns:
            Task: The task object if found, None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            int: The next available ID
        """
        return self.next_id