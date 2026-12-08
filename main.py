#!/usr/bin/env python3
"""One line of advice for someone starting over.

Writes a single sentence to /output/entry.txt. Deterministic, stdlib only.
"""

import os

# The line: a fresh start is not a whole new life, it is one small thing
# finished today. Warm, specific, and something you can act on right now.
LINE = "You don't need a new life today \u2014 just one small thing finished."


def main() -> None:
    line = LINE.strip()
    assert line, "the line must not be empty"
    assert "\n" not in line, "the line must be a single line"
    assert 1 <= len(line) <= 120, f"line must be 1-120 chars, got {len(line)}"
    assert line.endswith("."), "the line must be one complete sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} chars to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
