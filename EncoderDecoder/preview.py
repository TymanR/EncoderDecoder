
import tkinter as tk
import importlib
import gui
import os
from pathlib import Path
import traceback

# Main window
root = tk.Tk()
root.title("Live Preview")

WIDTH = 420
HEIGHT = 700

root.geometry(
    f"{WIDTH}x{HEIGHT}+"
    f"{root.winfo_screenwidth() - WIDTH - 20}+50"
)

root.attributes("-topmost", True)

# Application container
container = tk.Frame(root)
container.pack(fill="both", expand=True)

# File to monitor
file_path = Path(__file__).with_name("gui.py")
last_modified = file_path.stat().st_mtime_ns


def reload_app():
    global gui

    try:
        # Reload module
        importlib.invalidate_caches()
        gui = importlib.reload(gui)

        # Remove previous widgets
        for widget in container.winfo_children():
            widget.destroy()

        # Build new GUI
        gui.build_ui(container)

        print("Preview updated!", flush=True)

    except Exception:
        traceback.print_exc()


def check_file():
    global last_modified

    try:
        modified = file_path.stat().st_mtime_ns

        if modified != last_modified:
            last_modified = modified
            print("Changes detected!", flush=True)
            reload_app()

    except Exception:
        traceback.print_exc()

    root.after(500, check_file)


# Initial preview
reload_app()

# Start file watcher
root.after(500, check_file)

root.mainloop()
