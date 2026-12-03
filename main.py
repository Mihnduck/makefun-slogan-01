#!/usr/bin/env python3
"""One-Line Slogan for make.fun — entry program.

Writes the chosen one-line slogan to /output/entry.txt. Deterministic,
no network, no input, no secrets. The text is 24 chars: inside the
1-140 char gate, one line, plain text.
"""
import os

ENTRY = "Tiny code. Big bounties."

def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
