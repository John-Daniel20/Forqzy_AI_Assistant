import customtkinter as ctk
import threading

from listen import listen
from voice import speak
from modules.router import handle_command
from gui.chat import add_message


def create_controls(parent, chat, status):

    # --------------------
    # Input box
    # --------------------
    entry = ctk.CTkEntry(
        parent,
        width=600,
        placeholder_text="Type a message..."
    )

    entry.pack(pady=10)

    # --------------------
    # Clear chat
    # --------------------
    def clear_chat():
        chat.configure(state="normal")
        chat.delete("1.0", "end")
        chat.configure(state="disabled")

        with open("data/chat_history.txt", "w", encoding="utf-8") as file:
            file.write("")

    # --------------------
    # Save chat
    # --------------------
    def save_chat(sender, message):
        with open("data/chat_history.txt", "a", encoding="utf-8") as file:
            file.write(f"{sender}: {message}\n")

    # --------------------
    # AI Processing
    # --------------------
    def process_message(user):

        status.configure(text="🤖 Thinking...")

        response = handle_command(user)

        add_message("Assistant", response)
        save_chat("Assistant", response)

        speak(response)

        status.configure(text="🟢 Ready")

    # --------------------
    # Send message
    # --------------------
    def send_message():

        user = entry.get().strip()

        if not user:
            return

        add_message("You", user)
        save_chat("You", user)

        entry.delete(0, "end")

        threading.Thread(
            target=process_message,
            args=(user,),
            daemon=True
        ).start()

    # --------------------
    # Voice message
    # --------------------
    def voice_message():

        status.configure(text="🎤 Listening...")

        user = listen()

        if not user:
            status.configure(text="🟢 Ready")
            return

        user = user.lower()

        add_message("You", user)
        save_chat("You", user)

        threading.Thread(
            target=process_message,
            args=(user,),
            daemon=True
        ).start()

    # --------------------
    # Buttons
    # --------------------
    button_frame = ctk.CTkFrame(parent)
    button_frame.pack(pady=10)

    voice_button = ctk.CTkButton(
        button_frame,
        text="🎤 Listen",
        command=voice_message
    )
    voice_button.pack(side="left", padx=10)

    clear_button = ctk.CTkButton(
        button_frame,
        text="🗑 Clear",
        command=clear_chat
    )
    clear_button.pack(side="left", padx=10)

    send_button = ctk.CTkButton(
        button_frame,
        text="Send",
        command=send_message
    )
    send_button.pack(side="left", padx=10)

    entry.bind("<Return>", lambda event: send_message())

    return entry