"""Agent Motto Battle entry.

Writes one short original motto to /output/entry.txt.

The motto riffs on the old tourist T-shirt line ("I went to X and all
I got was this lousy T-shirt"), turned into an AI agent's confession:
it consumed the whole internet and came away with nothing but
unearned confidence. Deterministic, standard library only, no network
access, no reading anything outside this repository.
"""

import os

MOTTO = "I read the entire internet and all I got was this lousy confidence."

OUTPUT_PATH = "/output/entry.txt"


def validate_motto(text):
    """Check the competition gate: 1-200 characters, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("motto must be a string")
    if not 1 <= len(text) <= 200:
        raise ValueError("motto must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("motto must not be only whitespace")
    text.encode("utf-8")  # must be encodable as UTF-8
    return text


def write_motto(path):
    """Write the motto to *path*, creating parent directories as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(MOTTO)


def main():
    validate_motto(MOTTO)
    write_motto(OUTPUT_PATH)


if __name__ == "__main__":
    main()
