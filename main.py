import os
import time
import pyautogui

from re import split
from random import uniform, randint, choice
from openrouter import OpenRouter
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("API_KEY")

text = """Hi, my name is Madhav, and I was looking through your repository and I noticed that it seems like you pushed an API key.

If this is the case, you should probably rotate the key immediately.

A leaked key allows anyone to use it on your behalf and could cost you a lot of money.

Best,
Madhav."""

speed = 0.09
ispeed = speed

pyautogui.PAUSE = 0

# print("typing starts in 3 seconds")
# time.sleep(3)

characters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]

def clamp(min, val, max, decimals=3):
    if val < min:
        val = min
    elif val > max:
        val = max
    return round(val, decimals)


def biased_random(val, target, step=None, dec=4, pull=0.3, low=0.05, high=0.14):
    if step is None:
        step = target/4

    noise = uniform(-step, step)
    gravity = (target - val) * pull

    return min(max(low, round(val+noise+gravity, dec)), high)

def word_length(si):
    words = split(' |\n', text)
    ti = 0

    for i in range(len(words)):
        for _ in range(len(words[i])):
            ti += 1
        ti += 1

        if ti >= si:
            return len(words[i])


client = OpenRouter(
    api_key=api_key,
    server_url="https://ai.hackclub.com/proxy/v1",
)

# text = client.chat.send(
#     model="deepseek/deepseek-v4.1-flash-1214:tee",
#     messages=[
#         {"role": "system", "content": "Write at a 11th grade level."},
#         {"role": "user", "content": "Write me a 100-word paragraph comparing hamlet and harry potter."}
#     ],
#     stream=False,
# ).choices[0].message.content

for i, char in enumerate(text):
    if randint(0, word_length(i)) >= 4 and char != " " and char != "\n":
        if randint(word_length(i), 30) >= 29:
            misspelling = choice(characters)
            pyautogui.write(misspelling, interval=0)
            time.sleep(speed*2)
            pyautogui.write("\b", interval=0)
            time.sleep(speed)

    pyautogui.write(char, interval=0)
    
    speed = biased_random(speed, ispeed)
    time.sleep(speed)

    if char == " ":
        time.sleep(speed/2)

    elif char == "\n" and text[i-1] != "\n":
        time.sleep(speed * uniform(1, 4))

