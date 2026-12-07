#!/usr/bin/env python3
"""
Daily GitHub Contribution Tool

Task selection:
    - If today's task is already recorded, show that same task.
    - Otherwise, select the first task ID after the highest completed task ID.
    - Use --task ID when you intentionally want to select a specific task.

Usage:
    python daily_github.py
    python daily_github.py --status
    python daily_github.py --complete
    python daily_github.py --open
    python daily_github.py --task 150
    python daily_github.py --task 150 --complete
"""

from pathlib import Path
from datetime import date
import argparse
import json
import subprocess

ROOT = Path(__file__).resolve().parent
TASKS_FILE = ROOT / "tasks.json"
LOG_FILE = ROOT / "daily_log.json"


def load_json(path, default):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path, data):
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def next_sequential_task_id(tasks, log):
    """Return the first task after the highest completed task ID."""
    completed_ids = [
        entry.get("task_id")
        for entry in log.values()
        if isinstance(entry, dict)
        and entry.get("completed", False)
        and isinstance(entry.get("task_id"), int)
    ]

    highest_completed_id = max(completed_ids, default=0)

    next_task = next(
        (
            task
            for task in sorted(tasks, key=lambda item: item["id"])
            if task["id"] > highest_completed_id
        ),
        None,
    )

    return next_task["id"] if next_task else None


def today_task(tasks, log, task_override=None):
    today = date.today().isoformat()

    # Use the manually selected task when provided.
    if task_override is not None:
        return task_override

    # Preserve the task already recorded for today.
    if today in log:
        return log[today]["task_id"]

    # Continue sequentially from the highest completed task.
    return next_sequential_task_id(tasks, log)


def find_task(tasks, task_id):
    return next(
        (task for task in tasks if task["id"] == task_id),
        None
    )


def show_status(tasks, log, task_override=None):
    today = date.today().isoformat()
    tid = today_task(tasks, log, task_override)

    if tid is None:
        print("All tasks in tasks.json have been completed.")
        return

    task = find_task(tasks, tid)

    if task is None:
        print(f"Task #{tid} was not found in tasks.json.")
        return

    done = (
        today in log
        and log[today].get("task_id") == tid
        and log[today].get("completed", False)
    )

    print("\n=== DAILY GITHUB CONTRIBUTION ===")
    print(f"Date   : {today}")
    print(f"Task   : #{task['id']}")
    print(f"Domain : {task['domain']}")
    print(f"Work   : {task['task']}")
    print(f"Check  : {task['quality_check']}")
    print(f"Status : {'COMPLETED' if done else 'NOT COMPLETED'}")
    print("\nSuggested workflow:")
    print("  1. Create/update a file for today's work.")
    print("  2. Test it or review the result.")
    print("  3. Stage only the required files.")
    print('  4. git commit -m "Day: daily learning task"')
    print("  5. git push")
    print()


def complete_task(tasks, log, task_override=None):
    today = date.today().isoformat()
    tid = today_task(tasks, log, task_override)

    if tid is None:
        print("All tasks in tasks.json have been completed.")
        return

    task = find_task(tasks, tid)

    if task is None:
        print(f"Task #{tid} was not found in tasks.json.")
        return

    # daily_log.json stores one task per date. Never overwrite another task.
    existing_entry = log.get(today)
    if existing_entry and existing_entry.get("task_id") != tid:
        existing_id = existing_entry.get("task_id")
        print(
            f"Today's log already contains Task #{existing_id}. "
            f"Task #{tid} was not saved, and the existing record was preserved."
        )
        print("The tracker stores one task per date. Continue with the next task on a new date.")
        return

    if existing_entry and existing_entry.get("completed", False):
        print(f"Today's task #{tid} is already marked as complete.")
        return

    log[today] = {
        "task_id": tid,
        "domain": task["domain"],
        "task": task["task"],
        "completed": True
    }

    save_json(LOG_FILE, log)
    print(f"Marked today's task #{tid} as complete.")
    print("Now commit the actual work to GitHub when ready.")


def run_git(args):
    try:
        result = subprocess.run(
            ["git"] + args,
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False
        )
        print(result.stdout or result.stderr)
    except FileNotFoundError:
        print("Git was not found. Install Git and make sure 'git' works in Git Bash.")


def main():
    parser = argparse.ArgumentParser(
        description="Daily GitHub Contribution Tool"
    )

    parser.add_argument(
        "--status",
        action="store_true",
        help="Show today's task"
    )

    parser.add_argument(
        "--complete",
        action="store_true",
        help="Mark the selected task complete"
    )

    parser.add_argument(
        "--open",
        action="store_true",
        help="Show Git status"
    )

    parser.add_argument(
        "--task",
        type=int,
        metavar="ID",
        help="Select a specific task ID"
    )

    args = parser.parse_args()

    tasks = load_json(TASKS_FILE, [])
    log = load_json(LOG_FILE, {})

    if not tasks:
        print("tasks.json is missing or empty.")
        return

    if args.task is not None and find_task(tasks, args.task) is None:
        print(f"Invalid task ID: {args.task}")
        print(
            f"Available task IDs: "
            f"{min(t['id'] for t in tasks)} to "
            f"{max(t['id'] for t in tasks)}"
        )
        return

    if args.complete:
        complete_task(tasks, log, args.task)
    elif args.open:
        run_git(["status"])
    else:
        show_status(tasks, log, args.task)


if __name__ == "__main__":
    main()
