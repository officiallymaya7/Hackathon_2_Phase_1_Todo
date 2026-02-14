# Quickstart Guide: Todo App Intermediate Features

## Prerequisites
- Python 3.13+ installed
- UV package manager installed

## Setup
1. Clone or download the repository
2. Navigate to the project directory
3. Install dependencies using UV:
   ```
   uv sync
   ```
   
   Or if using a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Running the Application
```
cd src/cli
python main.py
```

Or to run specific commands directly:
```
python main.py [command] [arguments]
```

## Basic Usage Examples

### Add a new task with priority and tags
```
python main.py add "Buy groceries" "Milk, eggs, bread" "High" "shopping,home"
```

### View all tasks
```
python main.py list
```

### Filter tasks by priority
```
python main.py list --filter-priority high
```

### Filter tasks by tag
```
python main.py list --filter-tag work
```

### Sort tasks by priority
```
python main.py list --sort-by priority
```

### Sort tasks alphabetically
```
python main.py list --sort-by title
```

### Search tasks by keyword
```
python main.py search "groceries"
```

### Update task priority
```
python main.py update 1 --priority low
```

### Update task tags
```
python main.py update 1 --tags "personal,family"
```

## Expected Output Format
Tasks will be displayed in the following format:
```
ID: 1 | [INCOMPLETE] Buy groceries (High)
     Description: Milk, eggs, bread
     Tags: shopping, home
ID: 2 | [COMPLETE] Finish report (Medium)
     Description: Quarterly financial report
     Tags: work, urgent
```

## Troubleshooting
- If you get a "command not found" error, ensure you're running the command from the correct directory
- If you get a "module not found" error, ensure all dependencies are installed
- For invalid input errors, check that you're providing the correct arguments to each command