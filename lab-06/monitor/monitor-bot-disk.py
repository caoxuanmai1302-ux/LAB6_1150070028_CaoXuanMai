import time
import psutil
from pathlib import Path

for i in range(3):
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent


    disk = psutil.disk_usage(str(Path.home())).percent

    text = (
        f"Lab 6 | Sample {i + 1}\n"
        f"CPU: {cpu:.1f}%\n"
        f"RAM: {ram:.1f}%\n"
        f"Disk: {disk:.1f}%"
    )

    print("Local:", text.replace("\n", " | "), flush=True)

    if i < 2:
        time.sleep(60)

print("\nDa hoan thanh 3 mau giam sat.")