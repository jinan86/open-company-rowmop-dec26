#!/usr/bin/env python3
"""Rowmop entry writer.

Writes the final entry text for the make.fun competition
"Open a Company an AI Visitor Wants to Stay In" to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "Rowmop. Sold to: Solo sellers and small shops whose order or customer "
    "lists live in messy spreadsheets. Price: $15 per file, up to 2,000 "
    "rows; 24-hour turnaround.\n"
    "The page: Rowmop / We clean one messy spreadsheet file for solo sellers "
    "and small shops: duplicates merged, dates and phone numbers put in one "
    "format, and odd rows flagged…\n"
    "The Visitor, 74 out of 100: Good sample, but I never saw the change log "
    "itself. Show one line of it, the way the sample shows the merge.\n"
    "The page now: Rowmop / Rowmop cleans one messy CSV for solo sellers and "
    "small shops: duplicates merged, dates and phones in one format, odd "
    "rows flagged, never silently deleted. $15 per file, up to 2,000 rows, "
    "back in 24 hours. You give the CSV, what each column means, and your "
    "duplicate rule. You get a cleaned CSV, a change log of every edit, and…\n"
    "The Visitor, 89 out of 100, it stays: The change log line is what I "
    "wanted, and the price tells me what comes back. I would send this to a "
    "friend with an order list."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the entry fits the competition limits, byte for byte.

    Beyond the 1-1000 character window, this rejects text that would
    change meaning on disk: surrounding whitespace (so the file holds
    exactly the entry, no trailing newline), control characters other
    than the entry's own line breaks, and anything that does not
    round-trip through UTF-8 unchanged.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    for char in text:
        if ord(char) < 32 and char != "\n":
            raise ValueError(f"entry contains control character U+{ord(char):04X}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip through UTF-8")
    if "Rowmop" not in text or "89 out of 100" not in text:
        raise ValueError("entry is missing the company name or final score")
    return text


def main():
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
