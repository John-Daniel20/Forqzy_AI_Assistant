import customtkinter as ctk
from modules.reminder import get_reminders
from modules.notes import get_notes
from modules.memory import recall
from modules.reminder import add_reminder


def open_notes():

    window = ctk.CTkToplevel()
    window.title("Notes")
    window.geometry("400x400")

    box = ctk.CTkTextbox(window)
    box.pack(fill="both", expand=True, padx=10, pady=10)

    notes = get_notes()

    if notes:
        box.insert("end", "\n".join(notes))
    else:
        box.insert("end", "No notes available.")

    box.configure(state="disabled")


def open_memory():

    window = ctk.CTkToplevel()
    window.title("Memory")
    window.geometry("400x400")

    box = ctk.CTkTextbox(window)
    box.pack(fill="both", expand=True, padx=10, pady=10)

    box.insert(
        "end",
        "Memory system is active.\n\n"
        "Saved information is stored in memory.json"
    )

    box.configure(state="disabled")


def open_reminders():

    window = ctk.CTkToplevel()
    window.title("Reminders")
    window.geometry("400x400")

    box = ctk.CTkTextbox(window)
    box.pack(fill="both", expand=True, padx=10, pady=10)

    reminders = get_reminders()

    if reminders:
        for reminder in reminders:
            box.insert(
                "end",
                f"📅 {reminder['task']}\n"
                f"⏰ {reminder['time']}\n\n"
            )
    else:
        box.insert("end", "No reminders.")

    box.configure(state="disabled")