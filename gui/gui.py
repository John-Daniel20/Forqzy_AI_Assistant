from gui.page_manager import PageManager
from modules.plugin_loader import load_plugins
from modules.reminder_service import start_reminder_service
from gui.content import create_content
from gui.sidebar import create_sidebar
import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("Forqzy AI Assistant")
app.geometry("900x600")

main_frame = ctk.CTkFrame(app)
main_frame.pack(fill="both", expand=True, padx=10, pady=10)

content, page_manager = create_content(main_frame)

create_sidebar(
    main_frame,
    page_manager
)



start_reminder_service()

load_plugins()

app.mainloop()