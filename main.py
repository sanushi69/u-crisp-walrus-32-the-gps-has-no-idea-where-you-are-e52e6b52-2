#!/usr/bin/env python3
"""GPS Has No Idea Where You Are — entry 2.

Writes exactly one joke line, in the voice of a GPS unit speaking to a
driver who is completely lost, to /output/entry.txt.
"""

import os

LINE = " ".join(
    [
        "In 200 metres, turn left into Gerald's driveway.",
        "Gerald charges $5 a visit, and I have already paid twice.",
    ]
)


def main() -> None:
    # The sealed gate wants 1-200 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
