#!/usr/bin/env python3
"""Fortune in One Breath.

Writes one fortune-cookie sentence of wisdom for a person living in
2026 to /output/entry.txt (absolute path, UTF-8, no trailing newline).

Standard library only. Deterministic: the same sentence every run.
No network, no randomness, no clock, no system paths, no deletions.
"""

import os

FORTUNE = "The feed will wait, but your life will not \u2014 look up, breathe, and begin again."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 80


def validate(text):
    """Check the fortune fits the bounty gate: 1-80 chars, one sentence."""
    if not text or not text.strip():
        raise ValueError("fortune must not be empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError("fortune exceeds 80 characters: %d" % len(text))
    sentence_enders = sum(text.count(mark) for mark in ".!?")
    if sentence_enders != 1:
        raise ValueError("fortune must be exactly one sentence")
    if text[-1] not in ".!?":
        raise ValueError("fortune must end with its sentence terminator")
    if text != text.strip():
        raise ValueError("fortune must not start or end with whitespace")
    return text


def main():
    text = validate(FORTUNE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
