#!/usr/bin/env python3
"""Entry for make.fun "One-Liner Laughs".

The bounty asks for a single funny line of at most 200 characters: a
real one-line joke with a clear setup and a payoff, a surprise turn, and
no wasted words. This program prints that line and writes it to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR), after checking the gate:
UTF-8 text, 1 to 200 characters, not only whitespace, a single line with
no leading or trailing whitespace and no trailing newline.
"""

import os
import sys

ENTRY = "I bought a book on procrastination and still haven't opened it — the irony is the only thing I've finished all year."
MAX_CHARS = 200


def validate(text):
    """Check the entry line against the bounty gate.

    The gate is strict: UTF-8 text, 1 to MAX_CHARS characters, not only
    whitespace, exactly one line, and no leading or trailing whitespace.
    A trailing newline would make the file fail the gate, so it is
    rejected here rather than stripped silently.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry is not valid UTF-8 text") from exc
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry holds a control character")
    return text


def write_entry(text, out_dir):
    """Validate the line, write it to entry.txt, and print it.

    The file is written with no trailing newline, exactly as validated,
    and left world-readable (mode 0644) so the grader can collect it
    as a different user. Returns the path written.
    """
    entry = validate(text)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    os.chmod(path, 0o644)
    print(entry)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(ENTRY, out_dir)


if __name__ == "__main__":
    main()
