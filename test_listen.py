from listen import listen

while True:
    text = listen()

    if text:
        print("You said:", text)

    if text.lower() == "exit":
        break