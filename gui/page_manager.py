import customtkinter as ctk


class PageManager:

    def __init__(self, parent):

        self.parent = parent
        self.pages = {}

    def add_page(self, name, page):

        self.pages[name] = page

    def show_page(self, name):

        for page in self.pages.values():
            page.pack_forget()

        self.pages[name].pack(
            fill="both",
            expand=True
        )