Screenshot App — README

A small, cross-platform Tkinter GUI utility for taking timed desktop screenshots using pyautogui.
This application provides a simple interface with a countdown timer, non-blocking capture (background thread), automatic saving to the user’s Desktop, and optional automatic opening of the saved image. It includes robust error handling and clear user feedback.

What this does

When you press Take Screenshot, the app shows a short countdown (default 3 seconds) and then captures the full screen. The image file is saved to your Desktop with a timestamped filename (e.g. screenshot_1672531200000.png). After saving, the app attempts to open the image with the platform’s default image viewer. The UI remains responsive because the capture and file operations run on a background thread.

Features

Simple GUI built with tkinter.
Non-blocking countdown shown in the UI.
Background-thread screenshot & save to prevent UI freeze.
Saves images to the user’s Desktop with timestamped filenames.
Attempts to open the saved image automatically (Windows/macOS/Linux).
Clear error reporting via messagebox and console traceback.
Safe re-enabling of UI elements after capture completes.

Requirements

Python 3.8+ (3.10 or later recommended)
pyautogui (for screenshots)
Pillow (installed automatically as pyautogui dependency in most environments)
Standard library modules: tkinter, os, time, threading, traceback (these ship with Python)

Usage

Start the app: python screenshotgui.py. The GUI window appears with two buttons: Take Screenshot (3s) and Close.
Press Take Screenshot (3s). The label below the buttons shows the countdown (3 → 2 → 1). When it reaches 0, the app captures the whole screen.
The screenshot is saved to your Desktop as screenshot_<timestamp>.png. A messagebox shows the saved path and the app will attempt to open the image with your default image viewer.
Press Close to quit the app.
