import customtkinter as ctk

from gui.chat import create_chat
from gui.controls import create_controls


def create(parent):

    page = ctk.CTkFrame(parent)

    status = ctk.CTkLabel(
        page,
        text="🟢 Ready",
        font=("Arial", 14)
    )
    status.pack(pady=5)

    chat = create_chat(page)

    create_controls(
        page,
        chat,
        status
    )

    return page