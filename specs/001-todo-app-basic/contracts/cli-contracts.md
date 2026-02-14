# CLI Command Contracts: Todo In-Memory Python Console Application (Basic Level)

## Command Structure
All commands follow the pattern: `python main.py [command] [arguments]`

## Commands

### 1. Add Task
**Command**: `python main.py add "task title" ["optional description"]`
- **Purpose**: Add a new task to the todo list
- **Parameters**:
  - Positional 1: "task title" (required string, 1-100 characters)
  - Positional 2: "optional description" (optional string, 0-500 characters)
- **Response**: Confirmation message with the newly created task ID
- **Success**: Task added to the in-memory store with unique ID and completed=false
- **Failure**: Error message if title exceeds 100 characters

### 2. List Tasks
**Command**: `python main.py list`
- **Purpose**: Display all tasks in the todo list
- **Parameters**: None
- **Response**: Formatted list of all tasks showing ID, title, description, and completion status
- **Success**: All tasks displayed in readable format
- **Failure**: Message indicating no tasks exist

### 3. Update Task
**Command**: `python main.py update [task_id] ["new title"] ["new description"]`
- **Purpose**: Update the title or description of an existing task
- **Parameters**:
  - Positional 1: task_id (required integer)
  - Positional 2: "new title" (optional string, 1-100 characters)
  - Positional 3: "new description" (optional string, 0-500 characters)
- **Response**: Confirmation message of update
- **Success**: Task updated in the in-memory store
- **Failure**: Error message if task_id doesn't exist or if title exceeds 100 characters

### 4. Delete Task
**Command**: `python main.py delete [task_id]`
- **Purpose**: Remove a task from the todo list
- **Parameters**:
  - Positional 1: task_id (required integer)
- **Response**: Confirmation message of deletion
- **Success**: Task removed from the in-memory store
- **Failure**: Error message if task_id doesn't exist

### 5. Mark Complete/Incomplete
**Command**: `python main.py mark [task_id] [status]`
- **Purpose**: Toggle or set the completion status of a task
- **Parameters**:
  - Positional 1: task_id (required integer)
  - Positional 2: status (required string: "complete" or "incomplete")
- **Response**: Confirmation message of status change
- **Success**: Task completion status updated in the in-memory store
- **Failure**: Error message if task_id doesn't exist or status is invalid