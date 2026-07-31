import os
import subprocess

HOME = os.path.expanduser("~")


def open_folder(folder_name):
    folders = {
        "desktop": os.path.join(HOME, "Desktop"),
        "documents": os.path.join(HOME, "Documents"),
        "downloads": os.path.join(HOME, "Downloads"),
        "pictures": os.path.join(HOME, "Pictures"),
        "music": os.path.join(HOME, "Music"),
        "videos": os.path.join(HOME, "Videos"),
    }

    folder_name = folder_name.lower()

    if folder_name in folders:
        subprocess.Popen(f'explorer "{folders[folder_name]}"')
        return f"Opening {folder_name}."

    return "I couldn't find that folder."

def create_folder(name):
    path = os.path.join(HOME, "Desktop", name)

    try:
        os.makedirs(path, exist_ok=True)
        return f"Folder '{name}' created on your Desktop."

    except Exception as e:
        return f"Error: {e}"
    
def list_files(folder_name):
    import os

    folders = {
        "desktop": os.path.join(HOME, "Desktop"),
        "documents": os.path.join(HOME, "Documents"),
        "downloads": os.path.join(HOME, "Downloads"),
        "pictures": os.path.join(HOME, "Pictures"),
        "music": os.path.join(HOME, "Music"),
        "videos": os.path.join(HOME, "Videos"),
    }

    folder_name = folder_name.lower()

    if folder_name not in folders:
        return "I couldn't find that folder."

    try:
        items = os.listdir(folders[folder_name])

        if not items:
            return f"{folder_name.capitalize()} is empty."

        return "\n".join(items)

    except Exception as e:
        return f"Error: {e}"
    
def find_file(filename):
    import os

    search_locations = [
        os.path.join(HOME, "Desktop"),
        os.path.join(HOME, "Documents"),
        os.path.join(HOME, "Downloads"),
        os.path.join(HOME, "Pictures"),
        os.path.join(HOME, "Music"),
        os.path.join(HOME, "Videos")
    ]

    filename = filename.lower()

    for folder in search_locations:
        for root, dirs, files in os.walk(folder):
            for file in files:
                if filename in file.lower():
                    return f"Found:\n{os.path.join(root, file)}"

    return "I couldn't find that file."