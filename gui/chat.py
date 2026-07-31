import customtkinter as ctk

chat = None

def create_chat(parent):
    global chat_box

    chat_box = ctk.CTkTextbox(
        parent,
        width=800,
        height=400
    )

    chat_box.pack(fill="both", expand=True, padx=10, pady=10)

    chat_box.configure(state="disabled")

    return chat_box


def add_message(sender, message):
    chat_box.configure(state="normal")

    chat_box.insert("end", f"{sender}: {message}\n\n")

    chat_box.configure(state="disabled")

    chat_box.see("end")