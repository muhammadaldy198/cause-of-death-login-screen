# SPDX-License-Identifier: MIT
"""Login-ate-paragraph notice writer for the expired-session bounty."""

import os

# Session expired, the login ate the paragraph.
# The margins surviving carries the sting after the code.
# The last informative word stays margins with nothing after it.
# The reader who just lost work at the login supplies the wince.
#
# Read aloud it stops on the surviving edge, not on the loss:
# the loss is named first, the small remainder lands last.


def notice_text() -> str:
    words = [
        "SESSION_EXPIRED:",
        "the",
        "login",
        "ate",
        "your",
        "paragraph,",
        "spared",
        "the",
        "margins.",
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
