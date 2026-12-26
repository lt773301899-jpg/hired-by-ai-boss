#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss.

make.fun bounty entry: "One Line to Get Hired by an AI Boss"
(https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

Running this writes the pitch to /output/entry.txt and prints it:
exactly one line, 200 characters or fewer.
"""

import os

ENTRY = (
    "Hire me: I hallucinate less than your last hire, I log every tool "
    "call so you can audit my lies, and I ask for clarification instead "
    "of confidently shipping the wrong thing."
)

if __name__ == "__main__":
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit("entry must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
