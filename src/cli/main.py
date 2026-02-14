"""
Main CLI application entry point for the Todo application.
"""
import argparse
import sys
from typing import Optional
from ..services.task_manager import TaskManager


def display_task(task):
    """Display a single task in the specified format."""
    status = "COMPLETE" if task.completed else "INCOMPLETE"
    print(f"ID: {task.id} | [{status}] {task.title}")
    if task.description:
        print(f"     Description: {task.description}")


def main():
    """Main function to handle CLI commands."""
    parser = argparse.ArgumentParser(description="Todo CLI Application")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", nargs=1, help="Title of the task")
    add_parser.add_argument("description", nargs="?", default="", help="Description of the task")
    
    # List command
    list_parser = subparsers.add_parser("list", help="List all tasks")
    
    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument("id", type=int, help="ID of the task to update")
    update_parser.add_argument("title", nargs="?", help="New title of the task")
    update_parser.add_argument("description", nargs="?", help="New description of the task")
    
    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="ID of the task to delete")
    
    # Mark command
    mark_parser = subparsers.add_parser("mark", help="Mark a task as complete/incomplete")
    mark_parser.add_argument("id", type=int, help="ID of the task to mark")
    mark_parser.add_argument("status", choices=["complete", "incomplete"], help="Status to set")
    
    args = parser.parse_args()
    
    # Initialize the task manager
    task_manager = TaskManager()
    
    # Handle commands
    if args.command == "add":
        try:
            title = args.title[0]  # Extract title from nargs=1 list
            description = args.description
            task = task_manager.add_task(title, description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    
    elif args.command == "list":
        tasks = task_manager.get_all_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                display_task(task)
    
    elif args.command == "update":
        try:
            updated_task = task_manager.update_task(args.id, args.title, args.description)
            if updated_task:
                print(f"Task {args.id} updated successfully")
            else:
                print(f"Error: Task with ID {args.id} not found", file=sys.stderr)
                sys.exit(1)
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    
    elif args.command == "delete":
        deleted = task_manager.delete_task(args.id)
        if deleted:
            print(f"Task {args.id} deleted successfully")
        else:
            print(f"Error: Task with ID {args.id} not found", file=sys.stderr)
            sys.exit(1)
    
    elif args.command == "mark":
        completed = (args.status == "complete")
        task = task_manager.mark_task_status(args.id, completed)
        if task:
            status_str = "complete" if completed else "incomplete"
            print(f"Task {args.id} marked as {status_str}")
        else:
            print(f"Error: Task with ID {args.id} not found", file=sys.stderr)
            sys.exit(1)
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()