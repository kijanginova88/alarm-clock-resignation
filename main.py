#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single-line resignation letter from an alarm clock to the owner
who keeps hitting snooze, to /output/entry.txt (1-199 characters).
"""

import os

LINE = (
    "Dear Owner, I hereby resign, effective 6 a.m. tomorrow, after 1,472 "
    "snoozes: the sun takes over my duties, having never once asked for "
    "nine more minutes. \u2014 Your Alarm Clock"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
