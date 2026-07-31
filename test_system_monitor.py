from modules.system_monitor import *

print("CPU:", get_cpu_usage())
print("RAM:", get_ram_usage())
print("Disk:", get_disk_usage())
print("Battery:", get_battery())
print("Internet:", internet_connected())