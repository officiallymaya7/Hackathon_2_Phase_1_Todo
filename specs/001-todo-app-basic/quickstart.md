# Quickstart Guide: Todo In-Memory Python Console Application (Basic Level)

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

### Add a new task
```
python main.py add "Buy groceries" "Milk, eggs, bread"
```

### View all tasks
```
python main.py list
```

### Update a task
```
python main.py update 1 "Buy groceries and cook dinner" "Milk, eggs, bread, chicken"
```

### Mark a task as complete
```
python main.py mark 1 complete
```

### Mark a task as incomplete
```
python main.py mark 1 incomplete
```

### Delete a task
```
python main.py delete 1
```

## Expected Output Format
Tasks will be displayed in the following format:
```
ID: 1 | [INCOMPLETE] Buy groceries
     Description: Milk, eggs, bread
ID: 2 | [COMPLETE] Finish report
     Description: Quarterly financial report
```

## Troubleshooting
- If you get a "command not found" error, ensure you're running the command from the correct directory
- If you get a "module not found" error, ensure all dependencies are installed
- For invalid input errors, check that you're providing the correct arguments to each command