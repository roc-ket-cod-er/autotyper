import os
import sys
import time
import pyautogui

from re import split
from random import uniform
from openrouter import OpenRouter
from dotenv import load_dotenv

def get_env_path():
    if getattr(sys, "frozen", False):
        # 1. Check next to main.exe (e.g. in Downloads)
        exe_env = os.path.join(os.path.dirname(sys.executable), ".env")
        if os.path.exists(exe_env):
            return exe_env
        # 2. Fallback to .env bundled inside --onefile
        return os.path.join(sys._MEIPASS, ".env")
    return ".env"


load_dotenv(get_env_path())
api_key = os.environ.get("API_KEY", None)

text = """Red Rising is a sciene\x07c\x0b ficton\x07\x07i\x0b\x0b novel by Pierce Brown that follows Darrow, a young miner from Mars. At first, Darrow belives\x07\x07\x07e\x0b\x0b\x0b he is helping humanty\x07\x07i\x0b\x0b terraform the planet for future setlers\x07\x07\x07\x07t\x0b\x0b\x0b\x0b. He soon learns that the ruling Golds have built a socety\x07\x07\x07i\x0b\x0b\x0b on lies. The Reds are used as cheap labor\x07u\x0b and the Golds live in luxry\x07\x07u\x0b\x0b above them. Brown uses Darrow's story to explore class, power, and rebelion\x07\x07\x07l\x0b\x0b\x0b. The novel is fast and violent, but it also asks serous\x07\x07\x07i\x0b\x0b\x0b questions about what people owe to their comunities\x07\x07\x07\x07\x07\x07\x07m\x0b\x0b\x0b\x0b\x0b\x0b\x0b. The story is told through Darrow's point of view, so readers see the injustice through his eyes. The contrast between the mines and the Golds' cities makes the unfairness feel concrete.\n\nDarrow's transfomation\x07\x07\x07\x07\x07\x07r\x0b\x0b\x0b\x0b\x0b\x0b is central to the book. After his wife Eo is executed for singing a forbiden\x07\x07d\x0b\x0b song, he is rescued by the Sons of Ares. They give him a chace\x07\x07n\x0b\x0b to become a Gold and enter their brutl\x07a\x0b academy. Darrow must hide his past and compete against people who have trained for power their whole lives. His journey is not just about revenge. He has to decide whether he is fighting for himself or for the people he left behind. That conflict makes him more interesting than a simple hero. His friends and rivals at the academy are not just obstacles; they reveal different ways people respond to power.\n\nThe world building is one of the novel's strongest parts. Brown creates a clear hierarchy with colours, and each colour has a role in the socety\x07\x07\x07i\x0b\x0b\x0b. The Golds control the goverment\x07\x07\x07\x07n\x0b\x0b\x0b\x0b and military, while the Reds do dangerous work underground. This makes the injustice easy to understand, but the book also shows that the system is more complicated than one group being evil. Some Golds are cruel, while others are trapped by the same expectations. Darrow's time at the acadmy\x07\x07e\x0b\x0b shows how violence and competiton\x07\x07i\x0b\x0b can make people forget their princples\x07\x07\x07\x07i\x0b\x0b\x0b\x0b. The colour system is easy to dismiss as fantasy, but it echoes real questions about who gets opportunities and who is expected to obey.\n\nThe pacing is another strength. The novel moves from the mines to the academy quickly, and the action scenes are tense. Brown's first person naration\x07\x07\x07\x07\x07r\x0b\x0b\x0b\x0b\x0b makes Darrow's anger and confuson\x07\x07i\x0b\x0b feel immediate. Sometimes the slang and violence are intense, but they fit the world. The book also uses clifhangers\x07\x07\x07\x07\x07\x07\x07f\x0b\x0b\x0b\x0b\x0b\x0b\x0b and betrayls\x07\x07a\x0b\x0b to keep readers engaged. It is not subtle, but it is efective\x07\x07\x07\x07\x07\x07f\x0b\x0b\x0b\x0b\x0b\x0b. The dialogue is sharp, and Darrow's voice keeps the story personal even during large battles.\n\nOverall, Red Rising is a powerfull\x08 introdution\x07\x07\x07\x07c\x0b\x0b\x0b\x0b to a larger series. It combines action with a critque\x07\x07\x07i\x0b\x0b\x0b of class and privlege\x07\x07\x07\x07i\x0b\x0b\x0b\x0b. Darrow is not a perfect hero, which makes his choices matter more. The novel asks readers to think about loyalty, sacrifice, and who gets to decide the future. For students who enjoy dystopian fiction, Red Rising is a strong and memorble\x07\x07\x07a\x0b\x0b\x0b read. It is a good choice for readers who want a serious theme inside an exciting story."""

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

if api_key is not None:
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

    print("RAW:", repr(text))

clean_text = []
cursor = 0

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


if api_key is not None:
    text = client.chat.send(
        model="anthropic/claude-haiku-5.5",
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