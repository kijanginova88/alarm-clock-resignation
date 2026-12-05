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
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Verify the write round-trips: a partial write must fail loudly
    # at grade time instead of silently submitting a broken entry.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match the line"
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
