#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — make.fun entry.

Writes one single-sentence error message for an everyday human problem,
complete with a realistic error code, to /output/entry.txt.

Pure standard library, fully deterministic: the same bytes on every run.
The message is a fixed string (see DRAFTS.md for how it was revised);
no randomness, no network, no input files.
"""

import os
from pathlib import Path

ENTRY = (
    "Error E04: Sock not found \u2014 the washing machine has eaten one "
    "and returned the other as a warning to the rest."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
