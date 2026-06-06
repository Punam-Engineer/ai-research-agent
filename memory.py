import json
import os

MEMORY_FILE = "chat_history.json"


def load_history():

    if os.path.exists(MEMORY_FILE):

        with open(
            MEMORY_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    return []


def save_chat(message):

    history = load_history()

    history.append(message)

    with open(
        MEMORY_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            history,
            file,
            indent=4
        )


def get_history():

    return load_history()