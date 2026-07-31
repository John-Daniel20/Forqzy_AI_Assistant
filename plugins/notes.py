from modules.notes import add_note, get_notes

NAME = "Notes"

DESCRIPTION = "Create and view notes."

COMMANDS = [
    "take a note",
    "show my notes"
]


def run(user):

    user = user.lower().strip()

    if user.startswith("take a note"):

        note = user.replace("take a note", "").strip()

        if not note:
            return "What note would you like me to save?"

        return add_note(note)

    if user == "show my notes":

        notes = get_notes()

        if not notes:
            return "You don't have any notes."

        return "\n".join(notes)

    return None