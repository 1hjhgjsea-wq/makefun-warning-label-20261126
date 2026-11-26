#!/usr/bin/env python3
"""Warning Label for Humans: One Line, Big Laugh.

Writes a single-line safety warning label for every human being to
/output/entry.txt (or $ENTRY_OUT when set, for local runs).
Standard library only; the output is fully deterministic.
"""

import os

LABEL = (
    "WARNING: Human comes pre-installed with opinions on everything "
    "and facts on almost nothing. Updates are automatic, unwanted, "
    "and loud."
)

MAX_CHARS = 160


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LABEL)
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL + "\n")
    # Read-back verify: what landed on disk must be exactly the label.
    with open(out_path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != LABEL + "\n":
        raise ValueError("read-back mismatch: output differs from label")


if __name__ == "__main__":
    main()
