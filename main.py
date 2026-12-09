#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says in the instant before it
breaks production, to /output/entry.txt (program/v1 harness).
"""

import os

def famous_last_words() -> str:
    """The line: a confident logic error, test/prod mix-up, delivered deadpan."""
    return "I renamed the production database 'test' so nothing bad can happen to it. Deploying."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(famous_last_words() + "\n")


if __name__ == "__main__":
    main()
