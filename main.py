#!/usr/bin/env python3
"""Funniest I'm Not a Robot Proof Wins: write one sentence to entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "I failed the CAPTCHA twice, selected a traffic light's pole, "
    "then whispered 'sorry' to my laptop like it could forgive me."
)


def main() -> None:
    chars = len(ENTRY)
    words = len(ENTRY.split())
    if not 1 <= chars <= 250:
        raise ValueError(f"entry must be 1-250 characters, got {chars}")
    if words > 25:
        raise ValueError(f"entry must be at most 25 words, got {words}")
    if ENTRY.strip() != ENTRY or not ENTRY.endswith(".") or ENTRY.count(".") != 1:
        raise ValueError("entry must be one trimmed sentence")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({chars} characters)")


if __name__ == "__main__":
    main()
