# Data Model: Todo In-Memory Python Console Application (Basic Level)

## Task Entity

### Fields
- **id** (integer): Unique identifier for the task, auto-generated as incrementing integer starting from 1
- **title** (string): Required title of the task, minimum 1 character, maximum 100 characters
- **description** (string): Optional description of the task, can be empty, maximum 500 characters
- **completed** (boolean): Status indicating whether the task is completed (true) or incomplete (false), defaults to false

### Relationships
- No relationships with other entities in this basic implementation

### Validation Rules
- Title is required and must be between 1-100 characters
- Description is optional and can be up to 500 characters if provided
- ID must be unique within the application session
- Completed status must be a boolean value (true/false)

### State Transitions
- A task starts with `completed = false` when created
- A task can transition from `completed = false` to `completed = true` when marked as complete
- A task can transition from `completed = true` to `completed = false` when marked as incomplete

## In-Memory Storage Structure

### Task Storage
- A dictionary (hash map) where:
  - Keys are task IDs (integers)
  - Values are Task objects/instances
- Provides O(1) average time complexity for lookups, insertions, and deletions
- Ensures unique IDs as dictionary keys are inherently unique