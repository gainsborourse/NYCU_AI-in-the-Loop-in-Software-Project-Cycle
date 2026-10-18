from datetime import date

def add_task(tasks, title, due_date=None, priority="medium"):
    """Add a new task to the task list.

    Args:
        tasks (list): The list of existing task dictionaries.
        title (str): The task's title.
        due_date (date, optional): The task's due date. Defaults to None.
        priority (str): One of "high", "medium", "low". Defaults to "medium".

    Returns:
        list: The updated list of tasks.
    """
    tasks.append({
        "title": title,
        "due_date": due_date,
        "priority": priority,
        "completed": False,
    })
    return tasks


def mark_complete(tasks, title):
    """Mark a task as completed by title.

    Args:
        tasks (list): The list of task dictionaries.
        title (str): The title of the task to mark complete.

    Returns:
        bool: True if a matching task was found and updated, False otherwise.
    """
    for task in tasks:
        if task["title"] == title:
            task["completed"] = True
            return True
    return False


def get_overdue_tasks(tasks, current_date):
    """Return tasks that are past their due date and not yet completed.

    Tasks without a due date (due_date is None) have no deadline and are
    never considered overdue. A task due exactly on current_date is not
    overdue.

    Args:
        tasks (list): The list of task dictionaries.
        current_date (date): The date to compare due dates against.

    Returns:
        list: Tasks whose due_date is before current_date and which are
        not completed.
    """
    overdue = []
    for task in tasks:
        if (
            not task["completed"]
            and task["due_date"] is not None
            and task["due_date"] < current_date
        ):
            overdue.append(task)
    return overdue


def calculate_completion_rate(tasks):
    """Calculate the fraction of tasks that have been completed.

    Args:
        tasks (list): The list of task dictionaries.

    Returns:
        float: The ratio of completed tasks to total tasks, between 0.0 and 1.0.
            Returns 0.0 if the task list is empty.
    """
    if not tasks:
        return 0.0
    completed = sum(1 for t in tasks if t["completed"])
    return completed / len(tasks)
