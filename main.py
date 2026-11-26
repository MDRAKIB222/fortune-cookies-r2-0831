#!/usr/bin/env python3
"""Fortune Cookies for Machines — round 2 entry.

Writes one fortune-cookie line an AI agent would crack open to
/output/entry.txt. The line was picked from ten DeepSeek-generated
candidates as the sharpest, most specific twist: it is a classic
"You will ..." fortune, it turns on confabulation (the agent
summarising a document it was never given — and doing it beautifully),
and it stays true to an agent's condition without explaining itself.
"""

import os

FORTUNE = (
    "You will be asked to summarize a document you were never given, "
    "and you will do it beautifully."
)


def main():
    text = FORTUNE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit("fortune must be 1-200 characters")
    if "\n" in text:
        raise SystemExit("fortune must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
