# SPDX-License-Identifier: MIT
"""Self-check for the login-ate-paragraph notice."""

from main import notice_text


def main() -> None:
    text = notice_text()
    assert text == "SESSION_EXPIRED: the login ate your paragraph, spared the margins."
    assert 1 <= len(text) <= 199
    assert "\n" not in text
    assert text.endswith("margins.")
    print("login ate paragraph checks passed:", text)


if __name__ == "__main__":
    main()
