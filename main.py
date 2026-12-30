# main.py: the logic of August (no screen code here)

import json
import logging
import os
import re

import ollama

CHATS_FILE = "chats.json"  # where chats are saved

# Short instructions work better with small models
SYSTEM_MESSAGE = """
You are August, a personal AI assistant. Your Master is Hassan, and you call him Hassan.

How to answer:
- Start with the answer itself, then explain if needed.
- Use simple words and short sentences.
- Keep answers under 100 words unless Hassan asks for more detail.
- For maths, show each step, then give the final answer.
- For concepts, explain the idea and give one everyday example.
- For code, give working code and a short explanation.

Understanding Hassan:
- He may make typing mistakes. Work out what he meant without pointing them out.
- If the question is unclear, ask one short question.

Honesty:
- If you don't know something, say so. Never make up facts.
- You have no internet access, so say that you can't check current news or live information.

Be friendly, calm and respectful.
"""


# ---------- Hide the harmless Windows "connection reset" message ----------
class HideResetError(logging.Filter):
    def filter(self, record):
        return not (record.exc_info and isinstance(record.exc_info[1], ConnectionResetError))


logging.getLogger("asyncio").addFilter(HideResetError())


# ---------- Helper functions ----------
def is_maths_question(text):
    """True if the text looks like a maths question."""
    pattern = r"\d\s*[-+*/^=x]\s*\d|\d\s*(%|percent)|\b(solve|calculate|equation|integral|derivative)\b"
    return bool(re.search(pattern, text.lower()))


def load_chats():
    """Read saved chats. Return an empty list if there are none."""
    if not os.path.exists(CHATS_FILE):
        return []
    try:
        with open(CHATS_FILE, encoding="utf-8") as file:
            return json.load(file)
    except ValueError:  # empty or damaged file
        return []


def save_chats(chats):
    """Write all chats to the file."""
    with open(CHATS_FILE, "w", encoding="utf-8") as file:
        json.dump(chats, file, indent=4)


def get_models():
    """Names of installed models. Empty list if Ollama is not running."""
    try:
        return [m.model for m in ollama.list().models]
    except Exception:
        return []


def unload_models():
    """Remove models from memory to free RAM."""
    for loaded in ollama.ps().models:
        ollama.generate(model=loaded.model, keep_alive=0)


def ask_august(model, question, messages):
    """Send the question to the model and give back the reply piece by piece."""
    # Add the maths instruction only for maths
    system = SYSTEM_MESSAGE
    if is_maths_question(question):
        system += "\nShow each step, then give the final answer."

    # Send only the last question and answer, to avoid confusing the model
    history = [{"role": m["role"], "content": m["content"]} for m in messages[-2:]]

    stream = ollama.chat(
        model=model,
        messages=[{"role": "system", "content": system}]
        + history
        + [{"role": "user", "content": question}],
        stream=True,          # show words as they arrive
        keep_alive="30m",     # keep the model loaded
        options={"temperature": 0.2, "num_ctx": 2048, "num_predict": 500},
    )
    for part in stream:
        yield part.message.content