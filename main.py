#!/usr/bin/env python3
# Revision 2 Des 2026: no logic change — entry output identical.
"""Apakah semua air sama? — one-line answer in Bahasa Indonesia.

Writes a single line (127 characters) to /output/entry.txt:
tap water is free and drunk by 270 million people every day, while
bottled water costs Rp5.000 for the same water — only the label and
the taste of prestige differ.
"""

from pathlib import Path

ENTRY = (
    "Tidak: air keran Rp0 diminum 270 juta orang tiap hari, "
    "air botol Rp5.000 isinya sama \u2014 yang beda cuma label "
    "dan rasa gengsinya."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
