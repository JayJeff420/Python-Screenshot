import pyautogui
img = pyautogui.screenshot()
print(type(img))
img.save("test_screenshot.png")
print("Saved test_screenshot.png")
