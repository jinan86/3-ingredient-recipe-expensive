#!/usr/bin/env python3
"""Write the 3-ingredient recipe entry line to /output/entry.txt.

Standard library only, no network.
"""

import os

ENTRY = "Brown 3 tbsp butter until nutty, scramble 6 eggs low and slow in it, finish with flaky salt — silky custardy eggs that taste like a Paris bistro breakfast."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Validation: exactly one line, 1-160 UTF-8 characters, not whitespace-only.
    if not ENTRY or not ENTRY.strip():
        raise SystemExit("entry must not be empty or whitespace-only")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be exactly one line")
    n = len(ENTRY.encode("utf-8"))
    if not 1 <= n <= 160:
        raise SystemExit(f"entry must be 1-160 UTF-8 characters, got {n}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
