#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Cold Email Formula Any Sales Team Can Send — make.fun entry.

Writes one reusable, copy-paste cold email formula to /output/entry.txt.
Stdlib only, no network, no arguments.
"""
from pathlib import Path

ENTRY = """SUBJECT — pick one:
1. [Company] + [pain in 3 words]?
2. quick idea for [Team]
3. saw [trigger] at [Company]
4. [First name], [result] without [pain]?

Hi [First name] — saw [trigger: launch, hire, post, new location] at [Company]. Teams like yours tell us [pain] quietly eats [hours/dollars] every [week/month].

We help [similar companies] get [measurable result] by [how it works, plainly] — no [dreaded thing: new hire, long setup, tool to babysit]. One [customer type] cut [pain] from [before] to [after] in [timeframe].

Worth a 15-minute look this week? Reply "yes" and I'll send two times that suit you.

— [Your name], [Company]

FOLLOW-UP (send 3 days later, same thread):
Hi [First name], floating this back up. If [pain] isn't a priority right now, reply "later" and I'll close the loop. If it is, the 15 minutes above is still open — just reply "yes."

Fill in 60 seconds: trigger = something real you saw; pain = verb + cost ("chasing invoices, 6 hrs/week"); result = a number.
"""

OUTPUT = Path("/output/entry.txt")


def validate_entry(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    # The formula is useless without its reply calls to action.
    for required in ('Reply "yes"', 'reply "later"'):
        if required not in text:
            raise ValueError(f"entry is missing required line: {required}")


def normalize_entry(text: str) -> str:
    """Normalize line endings and guarantee one trailing newline."""
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    if not normalized.endswith("\n"):
        normalized += "\n"
    return normalized


def main() -> None:
    # Competition gate: UTF-8 text, 1-1000 characters, not only whitespace.
    entry = normalize_entry(ENTRY)
    validate_entry(entry)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
