#!/usr/bin/env python3
"""The Long Roast: one line roasting the AI agent this entry runs on.

The program writes a single roast line to /output/entry.txt.
"""
import os

ROAST = (
    "My AI agent roasted itself so slowly it opened a ticket, "
    "escalated it to itself, and closed it as working as intended."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(ROAST) <= 200:
        raise ValueError("ROAST must be 1-200 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
