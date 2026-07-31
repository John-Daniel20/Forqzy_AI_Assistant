from listen import listen
from voice import speak
from modules.router import handle_command

speak("Hello Forqzy! I am ready. How can I help you?")

while True:
    user = listen().lower()

    if not user:
        continue

    response = handle_command(user)

    if response == "EXIT":
        speak("Goodbye Forqzy!")
        break

    if response:
        speak(response)