#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

Writes the one-line horoscope for a crypto wallet for next week to
/output/entry.txt. Pure Python 3.13 standard library, no network, no
randomness: every run writes byte-identical output.

The line (19 words, inside the 1-140 character gate):
    Next week your wallet's stars align: the coin you sold moons, gas
    triples, and Mercury retrograde takes the blame.
"""

import os
from pathlib import Path

LINE = (
    "Next week your wallet's stars align: the coin you sold moons, "
    "gas triples, and Mercury retrograde takes the blame."
)

# Gate limits from RULES.txt: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, and the task caps the line at 20 words.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140
MAX_WORDS = 20


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text of 1 to 140 characters, not only
    white space, on a single line, at most 20 words, with no leading
    or trailing whitespace and no double spaces (a judged one-liner
    should read cleanly, with every character earning its place).
    Returns the text unchanged."""
    assert GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS, (
        f"line is {len(text)} chars, gate is "
        f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
    )
    assert text.strip(), "line must not be only white space"
    assert text == text.strip(), (
        "line must not have leading or trailing whitespace"
    )
    assert "  " not in text, "line must not contain double spaces"
    assert "\n" not in text, "entry must be a single line"
    assert all(ord(c) >= 32 or c in "\t" for c in text), "no control chars"
    words = text.split()
    assert len(words) <= MAX_WORDS, (
        f"line is {len(words)} words, cap is {MAX_WORDS}"
    )
    return text


def main() -> None:
    text = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
