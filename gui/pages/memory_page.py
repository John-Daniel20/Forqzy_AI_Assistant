import customtkinter as ctk

def create(parent):

    page = ctk.CTkFrame(parent)

    ctk.CTkLabel(
        page,
        text="💬 Memory",
        font=("Arial", 28, "bold")
    ).pack(pady=20)

    return page