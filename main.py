"""
WinOptima - Windows 11 All-In-One Control Center & Debloater
Entry point file.
"""
import sys
import os
import ctypes

# Enable high DPI awareness on Windows for crisp typography
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1) # PROCESS_SYSTEM_DPI_AWARE
except Exception:
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass

# Ensure current directory is on python path
if getattr(sys, "frozen", False):
    base_dir = getattr(sys, "_MEIPASS", os.path.dirname(sys.executable))
else:
    base_dir = os.path.abspath(os.path.dirname(__file__))
sys.path.insert(0, base_dir)

from core.admin import is_admin, elevate_process
from ui.app import WinOptimaApp

def main():
    smoke_test = "--smoke-test" in sys.argv
    no_admin = "--no-admin" in sys.argv

    # Auto-request UAC elevation when launched as a standalone exe
    if getattr(sys, "frozen", False) and not smoke_test and not no_admin and not is_admin():
        elevate_process()

    app = WinOptimaApp()
    if smoke_test:
        app.update_idletasks()
        app.update()
        app.destroy()
        return
    app.mainloop()

if __name__ == "__main__":
    main()
