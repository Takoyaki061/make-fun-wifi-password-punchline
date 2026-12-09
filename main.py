#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes the picked one-line joke to /output/entry.txt (no trailing newline,
so the gate counts exactly the line itself: 90 characters, UTF-8).
"""

import os

LINE = "She said she needed space, so I gave her the guest network \u2014 five bars, zero access to me."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text == text.strip() and "\n" not in text
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
