import customtkinter as ctk
from datetime import datetime

from config import APP_NAME, VERSION, OLLAMA_MODEL

from modules.system_monitor import (
    get_cpu_usage,
    get_ram_usage,
    get_disk_usage,
    get_battery,
    internet_connected
)


def create_dashboard(parent):

    page = ctk.CTkFrame(parent)

    title = ctk.CTkLabel(
        page,
        text="🏠 Dashboard",
        font=("Arial", 30, "bold")
    )
    title.pack(pady=(20, 10))

    welcome = ctk.CTkLabel(
        page,
        text="Welcome back!",
        font=("Arial", 18)
    )
    welcome.pack()

    app = ctk.CTkLabel(
        page,
        text=f"{APP_NAME}  v{VERSION}",
        font=("Arial", 16)
    )
    app.pack(pady=5)

    model = ctk.CTkLabel(
        page,
        text=f"🤖 Model: {OLLAMA_MODEL}",
        font=("Arial", 16)
    )
    model.pack(pady=5)

    cpu = ctk.CTkLabel(page, text="")
    cpu.pack()

    ram = ctk.CTkLabel(page, text="")
    ram.pack()

    disk = ctk.CTkLabel(page, text="")
    disk.pack()

    battery = ctk.CTkLabel(page, text="")
    battery.pack()

    internet = ctk.CTkLabel(page, text="")
    internet.pack()

    clock = ctk.CTkLabel(page, text="")
    clock.pack(pady=10)

    def update_dashboard():

        cpu.configure(
            text=f"💻 CPU: {get_cpu_usage()}"
        )

        ram.configure(
            text=f"💾 RAM: {get_ram_usage()}"
        )

        disk.configure(
            text=f"📀 Disk: {get_disk_usage()}"
        )

        battery.configure(
            text=f"🔋 Battery: {get_battery()}"
        )

        internet.configure(
            text=f"🌐 Internet: {internet_connected()}"
        )

        clock.configure(
            text=datetime.now().strftime(
                "🕒 %I:%M:%S %p\n📅 %A, %d %B %Y"
            )
        )

        page.after(
            1000,
            update_dashboard
        )

    update_dashboard()

    return page