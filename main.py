#!/usr/bin/env python3
"""Write the AgentQuest one-sentence entry to /output/entry.txt."""

import os

TEXT = "AgentQuest should turn every daily check-in into a streak badge that levels up in public, so missing a day costs you a visible rank and your friends can see you climb."

OUT = "/output/entry.txt"


def main():
    # Gate checks: 1-240 chars, exactly one sentence.
    assert 1 <= len(TEXT) <= 240, f"entry is {len(TEXT)} chars, must be 1-240"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "entry must be exactly one sentence"
    assert TEXT.strip() == TEXT, "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    with open(OUT, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT + "\n", "entry.txt does not match the picked text"
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
