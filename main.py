#!/usr/bin/env python3
# One job, one file: this script writes a single excuse line and stops.
# It takes no arguments from the command line.
# It never opens an input file or reads anything back.
# It stays quiet on stdout the whole time it runs.
# What lands in the output file is exactly one line, newline-terminated.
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


# Filename the excuse is saved under.
OUTPUT_FILENAME = "entry.txt"


def output_dir() -> Path:
    """Where the finished entry file belongs, from the environment."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / OUTPUT_FILENAME
    out_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
