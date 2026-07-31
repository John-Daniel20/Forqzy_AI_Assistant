import customtkinter as ctk

from gui.settings import open_settings
from gui.panels import (
    open_notes,
    open_memory,
    open_reminders
)


def create_sidebar(parent, page_manager):

    sidebar = ctk.CTkFrame(parent, width=220)
    sidebar.pack(side="left", fill="y", padx=(0, 10))

    ctk.CTkLabel(
        sidebar,
        text="🤖 FORQZY AI",
        font=("Arial", 24, "bold")
    ).pack(pady=(20,5))

    ctk.CTkLabel(
        sidebar,
        text="Powered by Ollama",
        font=("Arial",12)
    ).pack(pady=(0,20))

    
    ctk.CTkButton(
        sidebar,
        text="🏠 Dashboard",
        command=lambda: page_manager.show_page("dashboard")
).pack(fill="x", padx=15, pady=5)
    
    ctk.CTkButton(
        sidebar,
        text="💬 Chat",
        command=lambda: page_manager.show_page("chat")
).pack(fill="x", padx=15, pady=5)
    
    
    ctk.CTkButton(
        sidebar,
        text="📝 Notes",
        command=open_notes
    ).pack(fill="x", padx=15, pady=5)

    ctk.CTkButton(
        sidebar,
        text="🧠 Memory",
        command=open_memory
    ).pack(fill="x", padx=15, pady=5)

    ctk.CTkButton(
        sidebar,
        text="📅 Reminders",
        command=open_reminders
    ).pack(fill="x", padx=15, pady=5)

    ctk.CTkButton(
        sidebar,
        text="📂 Files"
    ).pack(fill="x", padx=15, pady=5)

    ctk.CTkButton(
        sidebar,
        text="🌐 Browser"
    ).pack(fill="x", padx=15, pady=5)

    ctk.CTkButton(
        sidebar,
        text="⚙ Settings",
        command=open_settings
    ).pack(fill="x", padx=15, pady=5)

    ctk.CTkLabel(
        sidebar,
        text="────────────────",
        font=("Arial",10)
    ).pack(pady=15)

    ctk.CTkLabel(
        sidebar,
        text="🟢 Status: Ready",
        anchor="w"
    ).pack(fill="x", padx=15)

    ctk.CTkLabel(
        sidebar,
        text="🧠 Model: llama3.2:3b",
        anchor="w"
    ).pack(fill="x", padx=15)

    ctk.CTkLabel(
        sidebar,
        text="💾 Memory: Active",
        anchor="w"
    ).pack(fill="x", padx=15)

    ctk.CTkLabel(
        sidebar,
        text="Version 1.0",
        font=("Arial",11)
    ).pack(side="bottom", pady=20)

    return sidebar