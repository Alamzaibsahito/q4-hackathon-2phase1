from datetime import datetime
from dataclasses import dataclass

@dataclass
class Task:
    """
    Represents a task in the Todo application.
    
    Attributes:
        id (int): Unique identifier for the task
        title (str): Title of the task (required)
        description (str): Detailed description of the task (optional)
        completed (bool): Indicates whether the task is completed (default: False)
        created_at (datetime): Timestamp when the task was created
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        """Initialize the created_at field if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()

    def __str__(self):
        """String representation of the task."""
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}: {self.title} - {self.description} (Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')})"

    def mark_complete(self):
        """Mark the task as complete."""
        self.completed = True

    def mark_incomplete(self):
        """Mark the task as incomplete."""
        self.completed = False

    def toggle_completion(self):
        """Toggle the completion status of the task."""
        self.completed = not self.completed