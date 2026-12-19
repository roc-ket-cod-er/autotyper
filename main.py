import time
import pyautogui

from random import randint

test = """
Hi, my name is Madhav, and I was looking through your repository and I noticed that it seems like you pushed an API key.

If this is the case, you should probably rotate the key immediately.

A leaked key allows anyone to use it on your behalf and could cost you a lot of money.

Best,
Madhav.
"""
speed = 0.08

pyautogui.PAUSE = 0

print("typing starts in 3 seconds")
time.sleep(3)

def clamp(min, val, max, decimals=3):
    if val < min:
        val = min
    elif val > max:
        val = max
    return round(val, decimals)

for char in test:
    pyautogui.write(char, interval=0)
    print(speed)

    speed += randint(-10, 10) / 1000
    speed = clamp(0.04, speed, 0.15)
    time.sleep(speed)

    if char == " ":
        time.sleep(speed)

    if char == "\n":
        time.sleep(speed * randint(1, 8))