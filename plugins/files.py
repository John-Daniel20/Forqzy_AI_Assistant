from modules.files import create_folder, open_folder

NAME = "Files"

DESCRIPTION = "Creates and opens folders."

COMMANDS = [
    "create folder",
    "open folder"
]


def run(user):

    user = user.lower().strip()

    if user.startswith("create folder"):

        folder = user.replace("create folder", "").strip()

        if not folder:
            return "Please provide a folder name."

        return create_folder(folder)

    if user.startswith("open folder"):

        folder = user.replace("open folder", "").strip()

        if not folder:
            return "Please provide a folder name."

        return open_folder(folder)

    return None