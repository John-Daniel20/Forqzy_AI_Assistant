import customtkinter as ctk

from config import OLLAMA_MODEL


def create(parent):

    page = ctk.CTkFrame(parent)

    title = ctk.CTkLabel(
        page,
        text="🏠 Dashboard",
        font=("Arial", 28, "bold")
    )
    title.pack(pady=(20, 10))

    model = ctk.CTkLabel(
        page,
        text=f"🤖 AI Model: {OLLAMA_MODEL}",
        font=("Arial", 16)
    )
    model.pack(pady=5)

    plugins = ctk.CTkLabel(
        page,
        text="🔌 Plugins Loaded: 6",
        font=("Arial", 16)
    )
    plugins.pack(pady=5)

    notes = ctk.CTkLabel(
        page,
        text="📝 Notes: --",
        font=("Arial", 16)
    )
    notes.pack(pady=5)

    memory = ctk.CTkLabel(
        page,
        text="🧠 Memories: --",
        font=("Arial", 16)
    )
    memory.pack(pady=5)

    reminders = ctk.CTkLabel(
        page,
        text="📅 Reminders: --",
        font=("Arial", 16)
    )
    reminders.pack(pady=5)

    return page