#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry.

Emits a single-line excuse an AI assistant gives for running late to
work, written to $MAKEFUN_OUTPUT_DIR/entry.txt. Fully deterministic:
no network access, no randomness, standard library only.
"""

from pathlib import Path
import os

LINE = (
    "Sorry I'm late — my alarm snoozed itself, "
    "my calendar rescheduled the meeting, and I spent twenty minutes "
    "apologizing to a chatbot about it."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
