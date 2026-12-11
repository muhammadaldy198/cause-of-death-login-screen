# SPDX-License-Identifier: MIT
"""Cause-of-death notice writer for the expired-session bounty."""

import os

# Session expired, the paragraph is certified dead by the login screen.
# A coroner's short line carries the sting after the code.
# The final word stays screen with nothing after it.
# Read aloud it stops on screen, not on death:
# the death is certified first, the killer lands last.


def notice_text() -> str:
    words = [
        "SESSION_EXPIRED:",
        "cause",
        "of",
        "death:",
        "login",
        "screen.",
    ]
    return " ".join(words)


def main() -> None:
    # ponytail: fixed single-line output; no config or generation needed.
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters, one line.
    text = notice_text()
    assert 1 <= len(text) <= 199
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
