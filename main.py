"""Monday ate my alarm: the funniest one-line excuse.

Writes one line to /output/entry.txt: Monday ate the
alarm, hid the keys in yesterday's jeans, and left a
cold coffee to negotiate with.
"""
import os

ENTRY = (
    "Monday ate my alarm, hid my keys in yesterday's "
    "jeans, and left me negotiating with a cold coffee "
    "like it owed me money."
)
MAX_CHARS = 160  # bounty gate: one line, at most 160 characters
MIN_CHARS = 1


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry length out of range")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
