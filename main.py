from gui.assistant import app
from modules.plugin_loader import load_plugins

load_plugins()

app.mainloop()