#!/usr/bin/env python3
"""One-Line Slogan for make.fun — entry program.

Writes the chosen one-line slogan to /output/entry.txt. Deterministic,
no network, no input, no secrets. The text is 24 chars: inside the
1-140 char gate, one line, plain text.
"""
import os

ENTRY = "Tiny code. Big bounties."

# Bounty gate: 1-140 characters, one line, not only whitespace.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140


def check_entry(text: str) -> None:
    """Runtime self-check: fail loudly if the entry violates the bounty gate."""
    if not text.strip():
        raise SystemExit("ENTRY GATE VIOLATION: entry is empty or only whitespace.")
    chars = len(text)
    if chars < GATE_MIN_CHARS or chars > GATE_MAX_CHARS:
        raise SystemExit(
            f"ENTRY GATE VIOLATION: entry is {chars} chars, outside the "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS} gate."
        )
    if "\n" in text:
        raise SystemExit("ENTRY GATE VIOLATION: entry must be a single line.")


def main() -> None:
    check_entry(ENTRY)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
