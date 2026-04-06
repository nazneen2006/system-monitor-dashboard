import os
import shutil

def add_to_startup():
    startup_folder = os.path.join(
        os.environ["APPDATA"],
        r"Microsoft\Windows\Start Menu\Programs\Startup"
    )

    exe_path = os.path.abspath(__file__)  # for .py testing

    dest = os.path.join(startup_folder, "SystemMonitor.py")

    if not os.path.exists(dest):
        shutil.copy(exe_path, dest)
        print("Added to startup")