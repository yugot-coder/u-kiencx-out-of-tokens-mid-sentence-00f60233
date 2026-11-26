#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes one line, the error message an AI agent shows when it runs out of
tokens mid-sentence, to ``entry.txt`` in the output directory.

Usage:
    python3 main.py [--check]

The output directory is ``$MAKEFUN_OUTPUT_DIR`` when set, else ``/output``
when it exists, else ``./output``. ``--check`` re-reads the written file and
verifies it byte-for-byte (SHA-256) against the expected line, and validates
the competition gate: 1-140 characters, UTF-8, a single line, not only
whitespace.

Standard library only: no third-party imports, nothing to install.
"""

import hashlib
import os
import sys

ENTRY = "Error: out of tokens mid-sentence. This is not a cliffhanger. This is a budget."

EXPECTED_SHA256 = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()


def output_dir() -> str:
    """Pick the output directory, preferring the grader's variable."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def entry_path() -> str:
    """Full path of the file this entry writes."""
    return os.path.join(output_dir(), "entry.txt")


def validate(text: str) -> None:
    """Enforce the competition gate on the line before writing it."""
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main(argv) -> int:
    """Write the entry, then verify it by reading it back."""
    validate(ENTRY)
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    with open(path, "rb") as handle:
        written = handle.read()
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256:
        print("mismatch: wrote %s, expected %s" % (digest, EXPECTED_SHA256),
              file=sys.stderr)
        return 1
    # Read-back check: the decoded text must equal the entry exactly,
    # so a stray newline or encoding slip cannot pass on hash alone.
    if written.decode("utf-8") != ENTRY:
        print("mismatch: read-back text differs from ENTRY", file=sys.stderr)
        return 1
    if "--check" in argv:
        print("check ok: %d chars, sha256 %s" % (len(ENTRY), digest))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
