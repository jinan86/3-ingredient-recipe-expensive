#!/usr/bin/env python3
"""One line: a 3-ingredient home recipe that tastes expensive.

Writes a single recipe line (1-160 UTF-8 characters) to /output/entry.txt.
Standard library only, no network.
"""

import os

ENTRY = (
    "Brown 3 tbsp butter until nutty, scramble 6 eggs low and slow in it, "
    "finish with flaky salt \u2014 silky custardy eggs that taste like a "
    "Paris bistro breakfast."
)


def main() -> None:
    line = ENTRY
    if not line or not line.strip():
        raise SystemExit("entry must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    n = len(line.encode("utf-8"))
    if not 1 <= n <= 160:
        raise SystemExit(f"entry must be 1-160 UTF-8 characters, got {n}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
