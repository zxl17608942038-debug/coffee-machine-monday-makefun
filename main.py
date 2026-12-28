#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday - one-liner for the make.fun bounty.

Coffee machine: steeping patience, Monday one cup at a time.
Final revision: re-read the brief; verified twice under the limit.
Parent test 2026-12-28: ran twice, entry.txt 97 chars, deterministic.
"""
import os
from pathlib import Path

LINE = "I'm not slow, I'm steeping your patience — Monday gets one cup at a time, same as the rest of us."
LIMIT = 160


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
