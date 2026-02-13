# task_priority_scheduler.py - Console Version with Guaranteed Save

import heapq
import json
import os
from datetime import datetime
from typing import List


class Task:
    def __init__(self, task_id: int, description: str, priority: int, due_date: str = None):
        self.task_id = task_id
        self.description = description.strip()
        self.priority = max(1, min(10, priority))
        self.due_date = due_date
        self.created_at = datetime.now()

    def __lt__(self, other):
        return self.priority < other.priority

    def __str__(self):
        due = f" (Due: {self.due_date})" if self.due_date else ""
        return f"#{self.task_id} | {self.description} | Priority: {self.priority}{due}"


class TaskScheduler:
    def __init__(self, filename: str = "tasks.json"):
        self.filename = filename
        self.tasks: List[Task] = []
        self.completed: List[Task] = []
        self.next_task_id = 1
        self._load_tasks()

    def _load_tasks(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    data = json.load(f)
                    self.next_task_id = data.get("next_id", 1)
                    for t in data.get("pending", []):
                        task = Task(t["id"], t["desc"], t["pri"], t.get("due"))
                        heapq.heappush(self.tasks, task)
                    for t in data.get("completed", []):
                        self.completed.append(Task(t["id"], t["desc"], t["pri"], t.get("due")))
                print(f"Loaded {len(self.tasks)} pending tasks")
            except Exception as e:
                print(f"Error loading: {e}")

    def _save_tasks(self):
        data = {
            "next_id": self.next_task_id,
            "pending": [
                {"id": t.task_id, "desc": t.description, "pri": t.priority, "due": t.due_date}
                for t in self.tasks
            ],
            "completed": [
                {"id": t.task_id, "desc": t.description, "pri": t.priority, "due": t.due_date}
                for t in self.completed
            ]
        }
        try:
            with open(self.filename, 'w') as f:
                json.dump(data, f, indent=4)
            print(f"Saved tasks to {self.filename}")
        except Exception as e:
            print(f"Save failed: {e}")

    def add_task(self, description: str, priority: int = 5, due_date: str = None):
        task = Task(self.next_task_id, description, priority, due_date)
        heapq.heappush(self.tasks, task)
        self.next_task_id += 1
        self._save_tasks()  # <--- This saves every time you add
        print(f"Added: {task}")

    def complete_task(self):
        if not self.tasks:
            print("No tasks to complete")
            return None
        task = heapq.heappop(self.tasks)
        self.completed.append(task)
        self._save_tasks()  # <--- Saves after complete
        print(f"Completed: {task}")
        return task

    def show_pending(self):
        if not self.tasks:
            print("No pending tasks")
            return
        print("\nPENDING TASKS (sorted by priority):")
        sorted_tasks = sorted(self.tasks, key=lambda t: t.priority)
        for t in sorted_tasks:
            print(t)

    def show_completed(self):
        if not self.completed:
            print("No completed tasks")
            return
        print("\nCOMPLETED TASKS:")
        for t in reversed(self.completed):
            print(t)


# ─── Run it ────────────────────────────────────────────────────────────
if __name__ == "__main__":
    scheduler = TaskScheduler()

    scheduler.add_task("Finish DSA project documentation", priority=1, due_date="2025-03-10")
    scheduler.add_task("Revise Two Sum & Sliding Window", priority=3)
    scheduler.add_task("Apply to 5 companies", priority=2, due_date="2025-03-05")
    scheduler.add_task("Watch NeetCode DP playlist", priority=6)

    print("\nCurrent state:")
    scheduler.show_pending()

    print("\nCompleting highest priority task...")
    scheduler.complete_task()

    print("\nAfter completing:")
    scheduler.show_pending()
    scheduler.show_completed()

    print("\nCheck 'tasks.json' file in the same folder!")