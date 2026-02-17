import json
import os
import argparse
from datetime import datetime

FILE_NAME = "tasks.json"

# Load Tasks from JSON

def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("Error: Corrupted JSON file.")
            return {}
    return {}

# Save Tasks to JSON

def save_tasks(tasks):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(tasks, file, indent=4)
    except Exception as e:
        print("Error saving file:", e)

# Add Task

def add_task(tasks, title, deadline, priority):
    try:
        task_id = str(max(map(int, tasks.keys()), default=0) + 1)

        # Validate deadline format
        if deadline:
            datetime.strptime(deadline, "%Y-%m-%d")

        tasks[task_id] = {
            "title": title,
            "status": "incomplete",
            "deadline": deadline,
            "priority": priority.lower()
        }

        save_tasks(tasks)
        print(f"Task '{title}' added successfully.")

    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD.")

# View Tasks

def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    for task_id, task in tasks.items():
        print(
            f"[{task_id}] {task['title']} | "
            f"Status: {task['status']} | "
            f"Deadline: {task['deadline']} | "
            f"Priority: {task['priority']}"
        )

# Delete Task

def delete_task(tasks, task_id):
    try:
        if task_id in tasks:
            del tasks[task_id]
            save_tasks(tasks)
            print("Task deleted.")
        else:
            print("Task ID not found.")
    except Exception as e:
        print("Error deleting task:", e)

# Mark Complete

def mark_complete(tasks, task_id):
    try:
        if task_id in tasks:
            tasks[task_id]["status"] = "complete"
            save_tasks(tasks)
            print("Task marked complete.")
        else:
            print("Task ID not found.")
    except Exception as e:
        print("Error updating task:", e)

# Command Line Argument Setup

def main():
    tasks = load_tasks()

    parser = argparse.ArgumentParser(description="Professional Task Manager")

    parser.add_argument("action", choices=["add", "view", "delete", "complete"])
    parser.add_argument("--title", help="Title of the task")
    parser.add_argument("--deadline", help="Deadline (YYYY-MM-DD)")
    parser.add_argument("--priority", default="medium",
                        choices=["low", "medium", "high"])
    parser.add_argument("--id", help="Task ID")

    args = parser.parse_args()

    if args.action == "add":
        if not args.title:
            print("Title is required for adding task.")
        else:
            add_task(tasks, args.title, args.deadline, args.priority)

    elif args.action == "view":
        view_tasks(tasks)

    elif args.action == "delete":
        if args.id:
            delete_task(tasks, args.id)
        else:
            print("Task ID required.")

    elif args.action == "complete":
        if args.id:
            mark_complete(tasks, args.id)
        else:
            print("Task ID required.")


if __name__ == "__main__":
    main()
