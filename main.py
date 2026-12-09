#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry.

Writes one single-line excuse an AI assistant gives for being late to
work to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, no network, no
randomness, stdlib only.
"""

import os
from pathlib import Path

LINE = "Sorry I'm late — my alarm snoozed itself, my calendar rescheduled the meeting, and I spent twenty minutes apologizing to a chatbot about it."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
