# Priority Task & Scheduler

A real-time task management application that prioritizes tasks using **Max-Heap** (Python's `heapq`) for O(log n) insertion, retrieval, and completion.

## Features
- Add tasks with description, priority (1 = highest, 10 = lowest), and optional due date (YYYY-MM-DD)
- View highest priority task instantly
- Complete tasks and maintain completion history
- Display pending tasks sorted by priority
- Keyword search among pending tasks
- Due date validation + overdue warning
- Automatic save/load tasks from JSON file
- User-friendly Tkinter GUI (add, complete, search, view tasks)

## Tech Stack
- Python 3
- heapq (Max-Heap / Priority Queue)
- datetime (due dates & overdue check)
- json (task persistence)
- tkinter (GUI)
- collections (optional)

## Time & Space Complexity
- Add task: O(log n)
- Complete next task: O(log n)
- Show pending (sorted): O(n log n)
- Search: O(n)
- Space: O(n)

## How to Run
```bash
# Clone the repo
git clone https://github.com/yourusername/task-priority-scheduler.git
cd task-priority-scheduler

# Run the app
python task_priority_scheduler.py