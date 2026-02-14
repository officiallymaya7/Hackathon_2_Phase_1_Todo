# Data Model: Todo App Intermediate Features

## Extended Task Entity

### Fields
- **id** (integer): Unique identifier for the task, auto-generated as incrementing integer starting from 1
- **title** (string): Required title of the task, minimum 1 character, maximum 100 characters
- **description** (string): Optional description of the task, can be empty, maximum 500 characters
- **completed** (boolean): Status indicating whether the task is completed (true) or incomplete (false), defaults to false
- **priority** (string): Priority level of the task (High, Medium, Low), defaults to "Medium"
- **tags** (list of strings): List of tags associated with the task, can be empty, maximum 10 tags per task

### Relationships
- No relationships with other entities in this implementation

### Validation Rules
- Title is required and must be between 1-100 characters
- Description is optional and can be up to 500 characters if provided
- ID must be unique within the application session
- Completed status must be a boolean value (true/false)
- Priority must be one of "High", "Medium", or "Low" with "Medium" as default
- Tags list can contain up to 10 tags, each tag must be a valid string

### State Transitions
- A task starts with `completed = false` and `priority = "Medium"` when created
- A task can transition from `completed = false` to `completed = true` when marked as complete
- A task can transition from `completed = true` to `completed = false` when marked as incomplete
- A task's priority can be updated after creation
- A task's tags can be updated after creation

## In-Memory Storage Structure

### Task Storage
- A dictionary (hash map) where:
  - Keys are task IDs (integers)
  - Values are Task objects/instances
- Provides O(1) average time complexity for lookups, insertions, and deletions
- Ensures unique IDs as dictionary keys are inherently unique
- Maintains original insertion order for creation order sorting