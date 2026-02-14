"""
TaskManager service for managing tasks in memory.
"""
from typing import Dict, List, Optional
from ..models.task import Task


class TaskManager:
    """
    Service class for managing tasks with in-memory storage.
    Uses a dictionary with task IDs as keys and Task objects as values.
    Provides O(1) average time complexity for lookups, insertions, and deletions.
    """
    
    def __init__(self):
        """Initialize the TaskManager with empty storage and ID counter."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
    
    def add_task(self, title: str, description: Optional[str] = "") -> Task:
        """
        Add a new task with the given title and optional description.
        
        Args:
            title: Required title of the task (1-100 characters)
            description: Optional description of the task (up to 500 characters)
            
        Returns:
            The newly created Task object with a unique ID and incomplete status
            
        Raises:
            ValueError: If title doesn't meet length requirements
        """
        # Validate title length
        if not title or len(title) < 1 or len(title) > 100:
            raise ValueError("Title must be between 1 and 100 characters")
        
        if description and len(description) > 500:
            raise ValueError("Description must be no more than 500 characters")
        
        # Create task with unique ID
        task = Task(id=self._next_id, title=title, description=description, completed=False)
        self._tasks[self._next_id] = task
        
        # Increment ID for next task
        self._next_id += 1
        
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The Task object if found, None otherwise
        """
        return self._tasks.get(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.
        
        Returns:
            A list of all Task objects
        """
        return list(self._tasks.values())
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """
        Update an existing task's title or description.
        
        Args:
            task_id: The ID of the task to update
            title: New title (optional, 1-100 characters if provided)
            description: New description (optional, up to 500 characters if provided)
            
        Returns:
            The updated Task object if successful, None if task doesn't exist
            
        Raises:
            ValueError: If title doesn't meet length requirements
        """
        task = self._tasks.get(task_id)
        if not task:
            return None
        
        # Validate new title if provided
        if title is not None:
            if not title or len(title) < 1 or len(title) > 100:
                raise ValueError("Title must be between 1 and 100 characters")
            task.title = title
        
        # Validate new description if provided
        if description is not None:
            if len(description) > 500:
                raise ValueError("Description must be no more than 500 characters")
            task.description = description
        
        return task
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted, False if it didn't exist
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
    
    def mark_task_status(self, task_id: int, completed: bool) -> Optional[Task]:
        """
        Update a task's completion status.
        
        Args:
            task_id: The ID of the task to update
            completed: The new completion status (True for complete, False for incomplete)
            
        Returns:
            The updated Task object if successful, None if task doesn't exist
        """
        task = self._tasks.get(task_id)
        if not task:
            return None
        
        task.completed = completed
        return task