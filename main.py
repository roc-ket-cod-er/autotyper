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
            "content": (
                "Write at an Ontarian 12th grade level, in plain text. Make sure to include apostrophes when required. "
                "Do not sound like AI, make sure the text sounds fully authentic, with zero trace of it being generated. "
                "Use '\\a' to move your text caret left, '\\d' to move your text caret right, and '\\b' to delete a character. "
                "Ensure that there are misspellings in your work, and then use '\\b', '\\a', and '\\d' to go back and fix them. "
                "IMPORTANT: Every time you use '\\a' to move left and insert/fix a letter, you MUST use the same number of '\\d' "
                "characters to move the caret back to the end of the word before typing the next letter or space. "
                "Additionally, ensure that longer words are more frequently misspelled, and the same goes for commonly misspelled words. "
                "Ensure that the final text, after the editing, is gramatically correct and has no misspelled words. "
                "Output ONLY the raw typed sequence"
            )
        },
        {"role": "user", "content": "Write a 50 word paragraph about Red Rising"}
    ],
    stream=False,
).choices[0].message.content

text = text.replace(r"\b", "\b").replace(r'\a', '\a').replace(r'\d', '\v')

clean_text = []
cursor = 0

print("RAW:", repr(text))

for i, char in enumerate(text):
    if not char in ["\b", "\a", "\v"]:
        clean_text.insert(cursor, char)
        cursor += 1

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
            if cursor > 0:
                cursor -= 1
                del clean_text[cursor]
            pyautogui.press('backspace')

            if text[i-1] == "\b":
                time.sleep(0.065)
            else:
                time.sleep(0.2)

        elif char == "\a":
            if cursor > 0:
                cursor -= 1
            pyautogui.press('left')
            if text[i-1] == "\a":
                time.sleep(0.065)
            else:
                time.sleep(0.2)

        elif char == "\v":
            if cursor < len(clean_text):
                cursor += 1
            pyautogui.press('right')
            if text[i-1] == "\v":
                time.sleep(0.065)
            else:
                time.sleep(0.2)

print("".join(clean_text))

text = client.chat.send(
    model="deepseek/deepseek-v4.1-flash-1214:tee",
    messages=[
        {
            "role": "system",
            "content": (
                "Use '\\a' to move your text caret left, '\\d' to move your text caret right, and '\\b' to delete a character. "
                "Use '\\b', '\\a', and '\\d' to go move around in the user's text to fix all grammar and spelling mistakes."
                "IMPORTANT: Every time you use '\\a' to move left and insert/fix a letter, you MUST use the same number of '\\d' "
                "characters to move the caret back to the end of the word before typing the next letter or space. "
                "Output ONLY the raw typed sequence. Your cursor starts at the very last character."
            )
        },
        {"role": "user", "content": f"Fix my writing: {"".join(clean_text)}"}
    ],
    stream=False,
).choices[0].message.content

if not text:
    print("Pass 2 returned no edits: skipping.")
else:
    text = text.replace(r"\b", "\b").replace(r'\a', '\a').replace(r'\d', '\v')
    cursor = len(clean_text)
    
    print("RAW:", repr(text))

    for i, char in enumerate(text):
        if not char in ["\b", "\a", "\v"]:
            clean_text.insert(cursor, char)
            cursor += 1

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
                if cursor > 0:
                    cursor -= 1
                    del clean_text[cursor]
                    
                pyautogui.press('backspace')

                if text[i-1] == "\b":
                    time.sleep(0.065)
                else:
                    time.sleep(0.2)

            elif char == "\a":
                if cursor > 0:
                    cursor -= 1
                pyautogui.press('left')
                if text[i-1] == "\a":
                    time.sleep(0.065)
                else:
                    time.sleep(0.2)

            elif char == "\v":
                if cursor < len(clean_text):
                    cursor += 1
                pyautogui.press('right')
                if text[i-1] == "\v":
                    time.sleep(0.065)
                else:
                    time.sleep(0.2)

    print("".join(clean_text))