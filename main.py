#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes the picked one-line joke to /output/entry.txt with no trailing
newline, so the gate counts exactly the line itself: 90 characters, 92 bytes
UTF-8. The line is stored as a plain literal so it matches CANDIDATES.md
character for character.

Picked line (critique-picked from 16 candidates, see CANDIDATES.md):
the guest network IS the punchline — "space" snaps to a literal network,
then "five bars, zero access" snaps again inside the same breath.
"""

import os

LINE = "She said she needed space, so I gave her the guest network — five bars, zero access to me."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    # Gate: UTF-8 text of 1 to 140 characters, not only whitespace, one line.
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text == text.strip() and "\n" not in text
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Round-trip check: what landed on disk is exactly the picked line.
    with open(OUTPUT_PATH, "rb") as f:
        assert f.read().decode("utf-8") == text


if __name__ == "__main__":
    main()
