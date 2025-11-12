import time
import pyautogui
import tkinter as tk
from tkinter import messagebox
import os
import threading
import traceback

def start_screenshot(count_seconds=3):
    button.config(state=tk.DISABLED)
    close.config(state=tk.DISABLED)
    _countdown(count_seconds)

def _countdown(remaining):
    if remaining > 0:
        countdown_label.config(text=f"Taking screenshot in {remaining}...")
        root.after(1000, _countdown, remaining - 1)
    else:
        countdown_label.config(text="Capturing...")
        root.update_idletasks()
        t = threading.Thread(target=_do_screenshot, daemon=True)
        t.start()

def _do_screenshot():
    try:
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        os.makedirs(desktop, exist_ok=True)

        name = int(round(time.time() * 1000))
        filepath = os.path.join(desktop, f'screenshot_{name}.png')
        img = pyautogui.screenshot()
        img.save(filepath)
        opened = False
        try:
            if os.name == "nt":
                os.startfile(filepath)
                opened = True
            else:
                if sys.platform == "darwin":
                    os.system(f'open "{filepath}"')
                    opened = True
                else:
                    os.system(f'xdg-open "{filepath}"')
                    opened = True
        except Exception:
            opened = False
        if opened:
            root.after(0, lambda: messagebox.showinfo("Screenshot saved", f"Saved and opened:\n{filepath}"))
        else:
            root.after(0, lambda: messagebox.showinfo("Screenshot saved", f"Saved to Desktop:\n{filepath}"))

    except Exception as e:
        print("Screenshot error:")
        traceback.print_exc()
        root.after(0, lambda: messagebox.showerror("Screenshot Error", f"{type(e).__name__}: {e}"))
    finally:
        root.after(0, _restore_ui)

def _restore_ui():
    countdown_label.config(text="")
    button.config(state=tk.NORMAL)
    close.config(state=tk.NORMAL)

root = tk.Tk()
root.title("Screenshot App")

frame = tk.Frame(root)
frame.pack(padx=12, pady=12)

button = tk.Button(frame, text="Take Screenshot (3s)", command=lambda: start_screenshot(3))
button.pack(side=tk.LEFT, padx=(0,6))

close = tk.Button(frame, text="Close", command=root.destroy)
close.pack(side=tk.LEFT)

countdown_label = tk.Label(root, text="", font=("Segoe UI", 11))
countdown_label.pack(pady=(8,0))

root.mainloop()
