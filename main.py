import time
import pyautogui

from random import randint

test = "automatically type this you dumb dumb"
speed = 0.025

print("typing starts in 5 seconds")
time.sleep(3)

def clamp(min, val, max, decimals=3):
    if val < min:
        val = min
    elif val > max:
        val = max
    return round(val, decimals)

for char in test:
    pyautogui.write(char)
    print(speed)

    speed += randint(-10, 10) / 1000
    speed = clamp(0.008, speed, 0.035)
    time.sleep(speed)

    if char == " ":
        time.sleep(speed)

    if char == "\n":
        time.sleep(speed * randint(1, 8))