import threading
import time

from plyer import notification

from modules.reminder import (
    get_due_reminders,
    mark_done
)

from voice import speak


def reminder_loop():

    while True:

        reminders = get_due_reminders()

        for reminder in reminders:

            notification.notify(
                title="🔔 Forqzy Reminder",
                message=reminder["task"],
                timeout=10
            )

            speak(
                f"Reminder. {reminder['task']}"
            )

            mark_done(reminder["task"])

        time.sleep(60)


def start_reminder_service():

    threading.Thread(
        target=reminder_loop,
        daemon=True
    ).start()