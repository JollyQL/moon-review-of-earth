"""Write one line as the Moon reviewing Earth.

Gate: one line, at most 140 characters, at /output/entry.txt. The judge
compares lines in pairs; a concrete thing the Moon would notice, funny
or quietly devastating, beats generic poetry.
"""

import os

LINE = (
    "I've pulled your tides for four billion years. You visited once, "
    "left footprints, then lit up so brightly you can't see me. Five stars."
)


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
