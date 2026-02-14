"""
Task model representing a single todo item.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with properties:
    ID (unique identifier), Title (required string), 
    Description (optional string), Completion Status (boolean - complete/incomplete)
    """
    id: int
    title: str
    description: Optional[str] = ""
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title or len(self.title) < 1 or len(self.title) > 100:
            raise ValueError("Title must be between 1 and 100 characters")
        
        if self.description and len(self.description) > 500:
            raise ValueError("Description must be no more than 500 characters")