#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the alarm clock's excuse note to entry.txt.

The line is the revised winner of the blind ten-variant tournament in
TOURNAMENT.md. The revision moves the excuse-note framing to the front,
adds the concrete 7:00 / 7:09 / 7:18 snooze scene so the slap is shown
rather than only summarised, and names the Stockholm-syndrome twist
outright instead of leaving it as vague "feelings". Standard library
only, fully offline.
"""

import os
import re
from pathlib import Path

ENTRY = (
    "Please excuse him: I rang at 7:00, 7:09 and 7:18; he slapped me "
    "quiet each time, and after 214 mornings I've developed Stockholm "
    "syndrome and now guard his sleep."
)

MAX_CHARS = 200
# Sentence-ending punctuation; the entry must contain exactly one,
# as its final character, so it reads as a single clean line.
_TERMINATORS = ".!?"
_LINK_OR_HANDLE = re.compile(r"https?://|www\.|@\w", re.IGNORECASE)


def validate(entry: str) -> None:
    """Enforce the bounty gate and format rules before writing."""
    if entry != entry.strip() or "\n" in entry or "  " in entry:
        raise ValueError("entry must be one tidy line, no stray whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )
    if entry[-1] not in _TERMINATORS or sum(
        entry.count(mark) for mark in _TERMINATORS
    ) != 1:
        raise ValueError("entry must be exactly one sentence")
    if _LINK_OR_HANDLE.search(entry):
        raise ValueError("entry must carry no links or account names")


def output_path() -> Path:
    """Resolve the output file, honouring the harness env vars."""
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    return Path(output_dir) / "entry.txt"


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write directly to the final path (no temp file), then pin the
    # mode so the gate reads it regardless of the process umask.
    path.write_text(ENTRY + "\n", encoding="utf-8")
    path.chmod(0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
