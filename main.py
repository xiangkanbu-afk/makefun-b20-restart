#!/usr/bin/env python3
"""Writes the honest restart popup one-liner to /output/entry.txt."""

import os

LINE = (
    "You were 47 minutes into the unsaved budget your boss needs by 9 AM - "
    "restart now so we can update the driver for a printer you don't own?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
