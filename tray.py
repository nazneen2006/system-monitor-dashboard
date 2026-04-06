import pystray
from PIL import Image, ImageDraw
from logger import start_logger, stop_logger
import threading

running = False

# 🎨 Create tray icon
def create_icon():
    img = Image.new('RGB', (64, 64), color=(13, 17, 23))
    d = ImageDraw.Draw(img)
    d.text((18, 20), "K", fill=(88, 166, 255))
    return img

# ▶️ Start logging (in background thread)
def start_action(icon, item):
    global running
    if not running:
        threading.Thread(target=start_logger, daemon=True).start()
        running = True
        print("Logging started")

# ⏹ Stop logging
def stop_action(icon, item):
    global running
    if running:
        stop_logger()
        running = False
        print("Logging stopped")

# ❌ Exit application
def exit_action(icon, item):
    stop_logger()
    icon.stop()
    print("Tray exited")

# 🚀 Run tray app
def run_tray():
    icon = pystray.Icon("Keylogger")

    icon.icon = create_icon()
    icon.title = "Keylogger Tool Running"

    icon.menu = pystray.Menu(
        pystray.MenuItem("Start Logging", start_action),
        pystray.MenuItem("Stop Logging", stop_action),
        pystray.MenuItem("Exit", exit_action)
    )

    print("Tray should appear now...")  # debug

    icon.run()   # MUST be blocking