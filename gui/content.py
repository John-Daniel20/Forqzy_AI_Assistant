import customtkinter as ctk

from gui.page_manager import PageManager
from gui.pages.dashboard import create_dashboard
from gui.pages.chat_page import create


def create_content(parent):

    content = ctk.CTkFrame(parent)

    content.pack(
        side="left",
        fill="both",
        expand=True
    )

    page_manager = PageManager(content)


    # ===========================
    # Pages
    # ===========================

    chat_page = create(content)

    dashboard_page = create_dashboard(content)


    # ===========================
    # Register pages
    # ===========================

    page_manager.add_page(
        "chat",
        chat_page
    )

    page_manager.add_page(
        "dashboard",
        dashboard_page
    )


    # Open chat first
    page_manager.show_page("chat")


    return content, page_manager