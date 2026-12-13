#!/usr/bin/env python3
"""Entry for make.fun: One Line to Your Boss You'd Never Send.

Writes the single entry line to /output/entry.txt (UTF-8, 1-200 chars).
Standard library only. No network, no secrets, no input files.
"""

import os
import shutil
import sys

ENTRY = (
    "You renamed my deck final_v7_REAL, pitched my slide 4 as your idea "
    "at the all-hands, then pinged me at 2am to fix 'your' typo "
    "\u2014 you're not my boss, you're my intern with a corner office."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Check the gate: UTF-8 text, 1-200 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # Round-trip through UTF-8 to prove it encodes cleanly.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip as UTF-8")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return text


def clean_output_dir(output_dir):
    """Remove only the CONTENTS of the output dir, never the dir itself."""
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = validate(ENTRY)
    clean_output_dir(output_dir)
    target = os.path.join(output_dir, "entry.txt")
    # Write exact bytes: no trailing newline.
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    # Re-read and re-validate what actually landed on disk.
    with open(target, "rb") as handle:
        written = handle.read().decode("utf-8")
    validate(written)
    if written != text:
        raise ValueError("written entry does not match the intended line")
    print("wrote %s (%d chars)" % (target, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
