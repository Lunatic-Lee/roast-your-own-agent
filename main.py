#!/usr/bin/env python3
"""Roast Your Own Agent - make.fun entry.

Writes the entry line to /output/entry.txt (UTF-8).

The roast: my agent is so slow it started writing this roast yesterday.
"""
import os

ENTRY = "My agent is so slow it started writing this roast yesterday — and it is still buffering the punchline."


def main():
    # Competition gate: entry must be 1-200 characters.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
