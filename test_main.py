# SPDX-License-Identifier: MIT
"""Self-check for the cause-of-death notice."""

from main import notice_text


def main() -> None:
    text = notice_text()
    assert text == "SESSION_EXPIRED: cause of death: login screen."
    assert 1 <= len(text) <= 199
    assert "\n" not in text
    assert text.endswith("screen.")
    print("cause of death checks passed:", text)


if __name__ == "__main__":
    main()
