"""my_solutions.py -- paste your code for Assignment 1 here.

Task 2:   sort_tasks_by_priority(tasks)
Part 2:   the code the model gave you for each prompt, first from the ORIGINAL
          prompt, then from your REWRITE (replace the old code each time):
              Prompt 1 -> add_subtask(tasks, parent_title, subtask_title)
              Prompt 2 -> format_task_line(task, today)
              Prompt 3 -> get_urgent_tasks(tasks, today)

Task 1 (get_overdue_tasks) and Task 3 (the docstring) go in task_manager.py instead.
Then run:  python check_my_work.py
"""
from datetime import date  # noqa: F401  (your code may need it)
import logging  # noqa: F401  (your code may need it)

# Paste your functions below this line.


# --- Task 2: sort_tasks_by_priority (Part 1, self-correction Turn 3) ---
from datetime import date

PRIORITY_ORDER = {"high": 0, "medium": 1, "low": 2}


def sort_tasks_by_priority(tasks):
    """Return a new list of tasks sorted by priority, then by due date.

    Higher-priority tasks come first. Within the same priority, tasks with
    earlier due dates come first, and tasks with no due date come last.
    Ties keep their original order. The original list is not modified.

    Args:
        tasks (list): The list of task dictionaries.

    Returns:
        list: A new list of the same task dictionaries, sorted.

    Raises:
        ValueError: If any task's priority is not one of "high", "medium",
            or "low".
    """
    def sort_key(task):
        priority = task["priority"]
        if priority not in PRIORITY_ORDER:
            raise ValueError(
                f"Invalid priority {priority!r} for task {task['title']!r}; "
                f"expected one of {list(PRIORITY_ORDER)}"
            )
        due_date = task["due_date"]
        is_undated = due_date is None
        # Undated tasks get date.max so the third element is always a date
        return (PRIORITY_ORDER[priority], is_undated, date.max if is_undated else due_date)

    return sorted(tasks, key=sort_key)


# --- Part 2, Prompt 1: code from the rewritten prompt ---
class TaskError(Exception):
    """Raised when a task manager operation cannot be completed."""


def add_subtask(tasks, parent_title, subtask_title):
    """Add a subtask to an existing task.

    The parent task is found by title. The match ignores upper/lower case
    and any spaces at the start or end of either title. The new subtask
    takes the parent's priority, has no due date, and starts as not completed.

    Args:
        tasks (list): The list of task dictionaries.
        parent_title (str): The title of the parent task. Case and spaces
            at the start or end are ignored.
        subtask_title (str): The title of the new subtask.

    Returns:
        list: The updated list of tasks. This is the same list object that
            was passed in.

    Raises:
        TaskError: If no task matches ``parent_title``.
    """
    target = parent_title.strip().lower()
    for task in tasks:
        if task["title"].strip().lower() == target:
            task.setdefault("subtasks", []).append({
                "title": subtask_title,
                "due_date": None,
                "priority": task["priority"],
                "completed": False,
            })
            return tasks
    raise TaskError(f"No task found with title {parent_title!r}")


# --- Part 2, Prompt 2: code from the rewritten prompt ---
from utils import due_label


def format_task_line(task, today):
    """Format a task as a one-line display string.

    The due-date part comes straight from ``utils.due_label`` and is not
    changed, so due dates are worded the same way on every screen.

    Args:
        task (dict): A task dictionary as created by ``add_task``, with
            "title", "priority" and "due_date" keys. It is not modified.
        today (date): The date to compare the task's due date against.

    Returns:
        str: A single line in the form "{title} [{priority}] - {due_label}",
            e.g. "Pay rent [low] - due in 5 days" or
            "Learn guitar [medium] - no due date".
    """
    # Turn any line breaks in the title or priority into spaces so the result
    # always stays on one line.
    title = " ".join(str(task["title"]).splitlines())
    priority = " ".join(str(task["priority"]).splitlines())
    label = due_label(task["due_date"], today)
    return f"{title} [{priority}] - {label}"


# --- Part 2, Prompt 3: code from the rewritten prompt ---
from datetime import date, timedelta


def get_urgent_tasks(tasks, today):
    """Return the urgent tasks, most urgent first.

    A task is urgent if it is not completed and at least one of the
    following is true:

    1. It is overdue: it has a due date and ``due_date < today``.
    2. It is due soon: it has a due date and
       ``today <= due_date <= today + 3 days`` (today through today+3,
       inclusive).
    3. Its priority is ``"high"``, regardless of its due date (including
       when ``due_date`` is None).

    Urgent tasks are ordered by due date, earliest first. Tasks with no due
    date are placed last. Tasks with the same due date (or both without a
    due date) keep their original relative order. The input list and its
    task dictionaries are not modified.

    Args:
        tasks (list): The list of task dictionaries.
        today (date): The reference date used to decide whether a task is
            overdue or due soon.

    Returns:
        list: A new list containing the urgent task dictionaries, most
            urgent first.
    """
    soon_limit = today + timedelta(days=3)

    urgent = []
    for task in tasks:
        if task["completed"]:
            continue
        due_date = task["due_date"]
        is_overdue = due_date is not None and due_date < today
        is_due_soon = due_date is not None and today <= due_date <= soon_limit
        is_high = task["priority"] == "high"
        if is_overdue or is_due_soon or is_high:
            urgent.append(task)

    # sorted() is stable, so tasks with equal keys keep their original order.
    # Undated tasks get key (True, today) and dated tasks get (False, due_date).
    # Tuples are compared one element at a time, and the first element already
    # differs between a dated and an undated task, so None is never compared
    # with a date.
    return sorted(
        urgent,
        key=lambda t: (
            t["due_date"] is None,
            t["due_date"] if t["due_date"] is not None else today,
        ),
    )
