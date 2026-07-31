NAME = "Calculator"

DESCRIPTION = "Performs mathematical calculations."

COMMANDS = [
    "calculate",
    "calc",
    "+",
    "-",
    "*",
    "/"
]


def run(user):

    text = user.lower().strip()

    if text.startswith("calculate"):
        expression = text.replace("calculate", "").strip()

    elif text.startswith("calc"):
        expression = text.replace("calc", "").strip()

    else:
        expression = text

    try:
        if any(op in expression for op in ["+", "-", "*", "/"]):
            result = eval(expression)
            return f"The answer is {result}"

    except Exception:
        return None

    return None