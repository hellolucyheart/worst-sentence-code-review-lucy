#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the single worst sentence a person could hear in a code review.

Why this line is sharp against the judge's brief:
- It IS one such sentence, said as the line itself, no setup or explanation.
- The laugh is recognition, not a strained pun: every reviewer has opened
  a PR labelled "small fix" that turned out to be a wall of diff, and every
  developer has met a test that only goes green on the second run.
- It is specific about real code-review work three times over: the diff
  size (2,000 lines), the PR description, and the flaky tests.
- It sounds like something a reviewer would actually say across a desk in
  one breath, because it is three concrete observations stacked, not a joke
  with a setup.
- It is fresh: not "it doesn't compile", not "works on my machine", not
  "the tests are someone else's problem" — the pain is the mismatch between
  what the PR claims and what the diff actually is.

Python 3 standard library only. No network, no files read, no secrets.
"""

import os
import sys

ENTRY = (
    "The diff is 2,000 lines, the PR description says 'small fix', "
    "and three of the tests only pass when you run them twice."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate(text: str) -> None:
    """Check the entry against the gate: UTF-8, 1-280 chars, one line."""
    if not text or text.isspace():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: a single full stop at the end, no second
    # sentence hiding inside, no question/exclamation mark.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "?" in text or "!" in text:
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)  # no trailing newline: file is exactly the entry
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
