#!/usr/bin/env python3
"""Confess, in one line, why the Wi-Fi router dies at the worst moment.

The router is not unreliable. It is keeping score: every ten-second
unplug-and-replug ritual gets repaid at the exact second it hurts most.
"""

import os

LINE = (
    "I don't crash during the final boss by accident; I wait until he's "
    "one hit from dead, because you keep unplugging me for ten seconds "
    "and calling that a conversation."
)


def main() -> None:
    # One line only: lands in two seconds, no line breaks, deadpan.
    assert 1 <= len(LINE) <= 280, f"line must be 1-280 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # No writable /output (e.g. running locally): drop it next to main.py.
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
