#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes a single quantum-themed one-liner to entry.txt and validates it
against the competition rules before writing anything to disk.
Standard library only.
"""

import os
import sys

JOKE = (
    "I entangled my qubits with my to-do list, so now every task is "
    "both done and not done, and I feel great about all of it."
)

ENTRY_MAX_CHARS = 280


def check_entry(line: str) -> str | None:
    """Return an error message if the line breaks a rule, else None."""
    if not (1 <= len(line) <= ENTRY_MAX_CHARS):
        return f"bad length: {len(line)} chars, allowed 1-{ENTRY_MAX_CHARS}"
    if "\n" in line or "\r" in line:
        return "must stay on one line"
    if not line.endswith("."):
        return "must finish with a full stop"
    if "because" in line.lower():
        return 'the word "because" is not allowed'
    return None


def main() -> int:
    line = JOKE

    problem = check_entry(line)
    if problem is not None:
        print(f"entry rejected: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)

    print(f"wrote {len(line)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
