import customtkinter as ctk

def create(parent):

    page = ctk.CTkFrame(parent)

    ctk.CTkLabel(
        page,
        text="💬 note",
        font=("Arial", 28, "bold")
    ).pack(pady=20)

    return page