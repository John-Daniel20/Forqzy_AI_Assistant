from modules.plugin_loader import run_plugins
from modules.conversation import clear_history
from modules.conversation import add_message
from modules.files import find_file
from modules.files import list_files
from modules.system import open_app
from modules.web import open_website
from modules.ai import ask_ai
from modules.reminder import add_reminder
from datetime import timedelta

def handle_command(user):
    user = user.lower().strip()
    
    response = run_plugins(user)

    if response:
        return response
        
    

    # Exit
    if "exit" in user or "goodbye" in user:
        
        return "EXIT"

    # Open website
    if user.startswith("open website"):
        site = user.replace("open website", "").strip()
        return open_website(site)

    if user.startswith("list files"):
        folder = user.replace("list files", "").strip()
        return list_files(folder)
    
    if user.startswith("find file"):
        filename = user.replace("find file", "").strip()
        return find_file(filename)


    # Open application
    if user.startswith("open"):
        app = user.replace("open", "").strip()
    # Search the web
        return open_app(app)
        

    if user == "clear conversation":
        clear_history()
        return "conversation history cleared"
    
    
    # Everything else goes to the AI
    answer = ask_ai(user)

    add_message("user", user)
    add_message("assistant", answer)

    return answer