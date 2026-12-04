#!/usr/bin/env python3
"""Variant 3: the router is a scorned partner. It caught the user cheating with the cafe WiFi, so it dropped the call on purpose. Pure stdlib, deterministic, offline."""

import os
import sys
from pathlib import Path

ENTRY_TEXT = "You cheated on me with the café WiFi yesterday, so I dropped your call mid-sentence. Don't text. We're done, and I'm keeping the password."

MIN_LENGTH = 1
MAX_LENGTH = 140


def check_gate(text):
    """Gate: 1-140 chars, a single line, valid UTF-8, not blank."""
    problems = []
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        problems.append("must be 1 to 140 chars, got %d" % len(text))
    if "\n" in text or "\r" in text:
        problems.append("must be a single line")
    if not text.strip():
        problems.append("must not be whitespace only")
    return problems


def main():
    """Self-check the gate, write entry.txt, print a summary."""
    problems = check_gate(ENTRY_TEXT)
    if problems:
        print("gate failed: " + "; ".join(problems), file=sys.stderr)
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY_TEXT, encoding="utf-8")
    print("wrote %s (%d characters)" % (target, len(ENTRY_TEXT)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
