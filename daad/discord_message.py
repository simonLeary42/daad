#!/bin/env python3
import os
import sys
import time
import textwrap
import json
from urllib import request, parse

DISCORD_MESSAGE_CHAR_LIMIT = 2000
AFTER_MESSAGE_SLEEP_SECONDS = 0.2


def main():
    if os.path.exists(".env.json"):
        with open(".env.json", "r", encoding="utf8") as f:
            os.environ.update(json.load(f))

    DISCORD_WEBHOOK_URL = os.environ["DISCORD_WEBHOOK_URL"]

    text_wrapper = textwrap.TextWrapper(
        break_long_words=False,
        break_on_hyphens=False,
        replace_whitespace=False,
        width=DISCORD_MESSAGE_CHAR_LIMIT,
    )
    _input = sys.stdin.read()

    # make sure that any one line will fit in one message
    _input_lines = []
    for line in _input.splitlines():
        # +1 for trailing newline
        if len(line) + 1 > DISCORD_MESSAGE_CHAR_LIMIT:
            _input_lines.extend(text_wrapper.wrap(line))
        else:
            _input_lines.append(line)

    messages = []
    current_message = "```ansi\n"
    for line in _input_lines:
        if len(current_message) + len(f"{line}\n```") > DISCORD_MESSAGE_CHAR_LIMIT:
            messages.append(current_message + "```")
            current_message = "```ansi\n"
        current_message += line + "\n"
    messages.append(current_message + "```")
    for message in messages:
        # print(f"message:\n{message}\nend of message")
        request.urlopen(
            request.Request(
                DISCORD_WEBHOOK_URL,
                data=parse.urlencode({"content": message}).encode(),
                headers={
                    "Content-Type": "application/x-www-form-urlencoded",
                    "User-Agent": "python-requests/2.22.0",
                },
            ),
            timeout=5,
        )
        time.sleep(AFTER_MESSAGE_SLEEP_SECONDS)


if __name__ == "__main__":
    main()
