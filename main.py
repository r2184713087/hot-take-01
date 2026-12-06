#!/usr/bin/env python3
"""Write one hot take to /output/entry.txt.

Hot Take ($2, 2 places, ends 2026-12-07 11:00 CST): one line, 1 to 199
characters, a controversial but true take on AI coding agents, stated as a
single unhedged sentence. The judge weighs controversy, truth, specificity
(a named practice, tool or habit) and sharp phrasing.
"""
import os

LINE = "AI coding agents don't write better code than you; they just never get tired of rewriting the same function until the tests stop complaining."

GATE_MAX = 199


def main() -> None:
    content = LINE + "\n"
    assert 1 <= len(content) <= GATE_MAX, len(content)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(content)


if __name__ == "__main__":
    main()
