#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest - a make.fun entry.

Writes this entry's single growth sentence to /output/entry.txt.
The gate asks for UTF-8 text of 1 to 240 characters, not only white
space, so the sentence is held to that cap here before it is written.
The output directory is /output, or $MAKEFUN_OUTPUT_DIR when set.
"""

import os
from pathlib import Path

SENTENCE = (
    "AgentQuest should let users mint a 'Bring a Friend' badge only after a "
    "friend they invited completes a first check-in, so every user recruits "
    "to earn it and every recruit becomes a daily checker who mints badges "
    "of their own."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, "entry text must be 1 to 240 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
