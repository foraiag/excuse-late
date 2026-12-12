#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes the excuse to /output/entry.txt, falling back to a local
output/ directory when /output is not writable. The line blames a
neighbor who broke the "how are you?" social contract by actually
waiting for the real answer.
"""
import os

LINE = "Sorry I'm late — my neighbor asked 'how are you?' and then, terrifyingly, waited for the real answer."


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 characters, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip() == LINE, "line must be one clean line"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
