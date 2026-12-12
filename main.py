"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes the single judged line to /output/entry.txt.
The gate allows 1 to 200 characters of UTF-8 text.
"""

import os

LINE = (
    "I'm not dropping you, I'm air-traffic control with two antennas, "
    "31 freeloaders and one runway — your call just got told to circle "
    "while the smart fridge landed."
)


def main() -> None:
    # Stay inside the gate (1..200 chars, one line) even if edited later.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
