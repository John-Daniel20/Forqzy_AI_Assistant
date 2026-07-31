import customtkinter as ctk

def open_settings():

    window = ctk.CTkToplevel()

    window.title("Settings")

    window.geometry("400x500")

    title = ctk.CTkLabel(
        window,
        text="Settings",
        font=("Arial", 24, "bold")
    )

    title.pack(pady=20)

    appearance = ctk.CTkOptionMenu(
        window,
        values=["Dark", "Light", "System"]
    )

    appearance.pack(pady=10)

    voice = ctk.CTkSwitch(
        window,
        text="Voice Responses"
    )

    voice.pack(pady=10)

    microphone = ctk.CTkSwitch(
        window,
        text="Voice Recognition"
    )

    microphone.pack(pady=10)