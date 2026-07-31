import psutil
import socket


def get_cpu_usage():
    return f"{psutil.cpu_percent(interval=0.5)}%"


def get_ram_usage():
    ram = psutil.virtual_memory()
    return f"{ram.percent}%"


def get_disk_usage():
    disk = psutil.disk_usage("/")
    return f"{disk.percent}%"


def get_battery():
    battery = psutil.sensors_battery()

    if battery is None:
        return "N/A"

    return f"{battery.percent}%"


def internet_connected():

    try:
        socket.create_connection(("8.8.8.8", 53), timeout=2)
        return "Connected"

    except OSError:
        return "Offline"