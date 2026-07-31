from modules.memory import remember, recall

NAME = "Memory"

DESCRIPTION = "Stores and recalls personal information."

COMMANDS = [
    "remember that my",
    "what is my"
]


def run(user):

    user = user.lower().strip()

    # Remember information
    if user.startswith("remember that my"):

        text = user.replace("remember that my", "").strip()

        if " is " not in text:
            return (
                "Please say something like:\n"
                "Remember that my favorite language is Python."
            )

        key, value = text.split(" is ", 1)

        remember(key.strip(), value.strip())

        return f"Okay! I'll remember that your {key} is {value}."

    # Recall information
    if user.startswith("what is my"):

        key = user.replace("what is my", "").strip()

        value = recall(key)

        if value:
            return f"Your {key} is {value}."

        return f"I don't remember your {key}."

    return None