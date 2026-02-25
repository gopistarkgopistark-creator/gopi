import psutil

# CPU
cpu = psutil.cpu_percent(interval=1)

# RAM
ram = psutil.virtual_memory().percent

# Disk
disk = psutil.disk_usage('/').percent

print("🖥️ System Health Report")
print("------------------------")
print(f"CPU Usage   : {cpu}%")
print(f"RAM Usage   : {ram}%")
print(f"Disk Usage  : {disk}%")