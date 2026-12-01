#!/usr/bin/env python3
"""One-Line Tech Roast — writes the entry line to /output/entry.txt."""

import os

# The roast: AI does the writing and the debugging, so the code
# claims the AI as its parent — a custody joke at tech's expense.
ENTRY = "AI wrote my code, debugged my code, and now my code is suing for custody."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
        f.flush()


if __name__ == "__main__":
    main()
