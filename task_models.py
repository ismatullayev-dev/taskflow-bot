from datetime import date

def validate_task(title, due=None):
    title = title.strip()
    if not 1 <= len(title) <= 200:
        raise ValueError("Task title must be 1–200 characters")
    if due is not None and date.fromisoformat(due).isoformat() != due:
        raise ValueError("Use YYYY-MM-DD")
    return title,due
