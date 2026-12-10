#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

The entry is a single growth idea for AgentQuest: duo streaks, a shared
check-in streak between two profiles. The invite that starts one forces a
friend to mint their first badge, and the shared streak gives both owners
a reason to check in every day.
"""

import os
from pathlib import Path

SENTENCE = (
    "Add duo streaks: two profiles share one check-in streak that only "
    "advances when both check in, so every invite makes a friend mint "
    "their first badge and nobody wants to be the one who kills a "
    "21-day streak at 11:58 p.m."
)


def output_path() -> Path:
    """Where the harness expects the entry text."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, f"entry is {len(SENTENCE)} chars"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SENTENCE + "\n", encoding="utf-8")
    # The grader reads /output as a different user than the program runs
    # as, so the entry file must be readable by everyone, not just us.
    os.chmod(path, 0o644)
    written = path.read_text(encoding="utf-8").strip()
    assert written == SENTENCE, "entry.txt does not hold the sentence"
    print(SENTENCE)


if __name__ == "__main__":
    main()
