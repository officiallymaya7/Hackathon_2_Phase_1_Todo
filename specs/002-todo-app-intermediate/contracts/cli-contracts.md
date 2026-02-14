# CLI Command Contracts: Todo App Intermediate Features

## Command Structure
All commands follow the pattern: `python main.py [command] [arguments]`

## Commands

### 1. Add Task with Priority and Tags
**Command**: `python main.py add "task title" ["optional description"] ["priority"] ["tag1,tag2"]`
- **Purpose**: Add a new task to the todo list with optional priority and tags
- **Parameters**:
  - Positional 1: "task title" (required string, 1-100 characters)
  - Positional 2: "optional description" (optional string, 0-500 characters)
  - Positional 3: "priority" (optional string: "High", "Medium", "Low"; defaults to "Medium")
  - Positional 4: "tags" (optional string: comma-separated tags, max 10 tags)
- **Response**: Confirmation message with the newly created task ID
- **Success**: Task added to the in-memory store with unique ID, priority, and tags
- **Failure**: Error message if title exceeds 100 characters or too many tags

### 2. List Tasks with Filters and Sorting
**Command**: `python main.py list [--filter-status completed|incomplete] [--filter-priority high|medium|low] [--filter-tag tagname] [--sort-by priority|title|creation]`
- **Purpose**: Display tasks with optional filtering and sorting
- **Parameters**:
  - Optional: --filter-status (filter by completion status)
  - Optional: --filter-priority (filter by priority level)
  - Optional: --filter-tag (filter by tag)
  - Optional: --sort-by (sort by priority, title, or creation order)
- **Response**: Formatted list of filtered and sorted tasks showing ID, title, description, priority, tags, and completion status
- **Success**: Filtered and/or sorted tasks displayed in readable format
- **Failure**: Message indicating no tasks match the filter criteria

### 3. Search Tasks
**Command**: `python main.py search "keyword"`
- **Purpose**: Search tasks by keyword in title or description
- **Parameters**:
  - Positional 1: "keyword" (required string to search for)
- **Response**: Formatted list of tasks containing the keyword
- **Success**: Matching tasks displayed in readable format
- **Failure**: Message indicating no tasks match the search term

### 4. Update Task Priority and Tags
**Command**: `python main.py update [task_id] [--priority high|medium|low] [--tags tag1,tag2]`
- **Purpose**: Update priority level or tags of an existing task
- **Parameters**:
  - Positional 1: task_id (required integer)
  - Optional: --priority (new priority level)
  - Optional: --tags (new comma-separated tags)
- **Response**: Confirmation message of update
- **Success**: Task priority and/or tags updated in the in-memory store
- **Failure**: Error message if task_id doesn't exist or invalid priority/tag values