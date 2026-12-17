#!/usr/bin/env python3
"""Write the entry text for the 'Two Hours Late, One Perfect Excuse' bounty."""

import os

ENTRY = (
    "Boss\u2014sorry, sorry\u2014woke up two hours late. Missed 9am call. "
    "My fault\u2014calling now! Dream-closed deal, woke shaking pillow's hand. "
    "It wants 20% commission and Sundays off."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
