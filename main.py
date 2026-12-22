"""Your Fridge Writes Your Dating Profile — one-line entry.

Writes exactly one funny line, the dating profile the fridge would
write from what is inside it, to /output/entry.txt (1-200 characters,
per the competition gate in competition.yaml).
"""

import os

LINE = (
    "Single man, 3 open hot sauces, 1 heroic egg, March pickles kept "
    "for emotional support \u2014 love is alive in here, it's just fermented."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, len(text)
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        # Local fallback only; the grader provides a writable /output.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
