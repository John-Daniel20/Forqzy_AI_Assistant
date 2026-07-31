import json
import os
from datetime import datetime

REMINDER_FILE = "data/reminders.json"


def load_reminders():
    if not os.path.exists(REMINDER_FILE):
        return []

    with open(REMINDER_FILE, "r") as file:
        return json.load(file)


def save_reminders(reminders):
    with open(REMINDER_FILE, "w") as file:
        json.dump(reminders, file, indent=4)


def add_reminder(task, reminder_time):

    reminders = load_reminders()

    reminders.append({
        "task": task,
        "time": reminder_time,
        "done": False
    })

    save_reminders(reminders)

    return "Reminder saved."


def get_reminders():
    return load_reminders()


def get_due_reminders():

    reminders = load_reminders()

    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    due = []

    for reminder in reminders:

        if (
            reminder["time"] <= now
            and not reminder["done"]
        ):
            due.append(reminder)

    return due


def mark_done(task):

    reminders = load_reminders()

    for reminder in reminders:

        if reminder["task"] == task:
            reminder["done"] = True

    save_reminders(reminders)
    
def delete_reminder(task):
    reminders = load_reminders()

    reminders = [
        reminder
        for reminder in reminders
        if reminder["task"] != task
    ]

    save_reminders(reminders)


def get_pending_reminders():
    reminders = load_reminders()

    return [
        reminder
        for reminder in reminders
        if not reminder["done"]
    ]