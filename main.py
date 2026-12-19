import time
import pyautogui

test = "automatically type this you dumb dumb"

print("typing starts in 5 seconds")
time.sleep(5)

pyautogui.write(test, interval=0.1)