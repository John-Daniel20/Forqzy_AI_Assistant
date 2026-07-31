from modules.reminder import add_reminder
from datetime import datetime, timedelta

NAME = "Reminders"

DESCRIPTION = "Creates reminders."

COMMANDS = [
    "remind me to"
]


def run(user):

    user = user.lower().strip()

    if not user.startswith("remind me to"):
        return None

    text = user.replace("remind me to", "").strip()

    if " at " not in text:
        return "Example: remind me to study at 18:30"

    task, time_text = text.rsplit(" at ", 1)

    try:

        reminder_time = datetime.strptime(
            time_text,
            "%H:%M"
        )

        now = datetime.now()

        reminder_time = reminder_time.replace(
            year=now.year,
            month=now.month,
            day=now.day
        )

        if reminder_time < now:
            reminder_time += timedelta(days=1)

        return add_reminder(
            task,
            reminder_time.strftime("%Y-%m-%d %H:%M")
        )

    except ValueError:
        return "Please use a 24-hour time like 18:30."

    return None