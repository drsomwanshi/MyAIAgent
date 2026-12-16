import datetime
import json
import os


def get_current_datetime() -> str:
    """Returns the current local date and time."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def save_note(title: str, content: str) -> str:
    """Saves a text note to a local JSON file."""
    filename = "notes.json"
    notes = []

    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            notes = json.load(f)

    notes.append({
        "timestamp": get_current_datetime(),
        "title": title,
        "content": content,
    })

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(notes, f, indent=2)

    return f"Successfully saved note titled '{title}'."
