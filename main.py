import os
import time
import pyautogui

from re import split
from random import uniform, randint, choice
from openrouter import OpenRouter
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("API_KEY")

text = """It's a wonderful day!"""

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


def biased_random(val, target, step=None, dec=4, pull=0.35, low=0.05, high=0.14):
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

text = client.chat.send(
    model="deepseek/deepseek-v4.1-flash-1214:tee",
    messages=[
        {
            "role": "system",
            "content": "Write at an Ontarian 12th grade level, in plain text. Make sure to include apostrophes when required. " +
                       "Do not sound like AI, make sure the text sounds fully authentic, with zero trace of it being generated. " +
                       "Use '\\a' to move your text caret left, '\\d' to move your text caret right, and '\\b' to delete a character. " +
                       "Ensure that there are mispellings in your work, and then use the '\\b', '\\a' and '\\d' characters to go back and fix them. " +
                       "Additionally, ensure that longer words are more frequently misspelled, and the same goes for commonly misspelled words. " +
                       "Ensure that the final text, after the editing, is gramatically correct and has no misspelled words."
        },
        {"role": "user", "content": "Write a 10 word statement about Red Rising"}
    ],
    stream=False,
).choices[0].message.content

text = text.replace(r"\b", "\b").replace(r'\a', '\a').replace(r'\d', '\v')

clean_text = ["", "", "", "", "", ""]
offset = 0

for i, char in enumerate(text):
    # if randint(0, word_length(i)) >= 4 and char != " " and char != "\n" and char != "\b":
    #     if randint(word_length(i), 35) >= 34:
    #         misspelling = choice(characters)
    #         pyautogui.write(misspelling, interval=0)
    #         time.sleep(speed*2)
    #         pyautogui.write("\b", interval=0)
    #         time.sleep(speed)


    if not char in ["\b", "\a", "\v"]:
        clean_text.insert(i+offset, char)

        pyautogui.write(char, interval=0)
        speed = biased_random(speed, ispeed)
        time.sleep(speed)

        if char == " ":
            time.sleep(speed/2)

        elif char == "\n" and text[i-1] != "\n":
            time.sleep(speed * uniform(1, 4))

        elif char in [".", ",", ";"]:
            time.sleep(speed * uniform(1, 3))
    else:
        if char == "\b":
            print("bkspace")
            offset -= 1
            del clean_text[i+offset]
            pyautogui.write(char, interval=0)
            if text[i-1] == "\b":
                time.sleep(0.05)
            else:
                time.sleep(0.2)

        elif char == "\a":
            pyautogui.press('left')
            if text[i-1] == "\a":
                time.sleep(0.05)
            else:
                time.sleep(0.2)
            offset -= 2
            print("left")

        elif char == "\v":
            pyautogui.press('right')
            if text[i-1] == "\v":
                time.sleep(0.05)
            else:
                time.sleep(0.2)
            print("right")

    print("".join(clean_text))