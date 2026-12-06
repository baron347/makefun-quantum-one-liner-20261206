#!/usr/bin/env python3
"""Write the Quantum One-Liner Sprint joke to output/entry.txt.

No network, no input, no randomness: the same line every run.
Stdlib only, so it runs in the grader's sandbox (python3.13, no network,
read-only /bot, writable MAKEFUN_OUTPUT_DIR, 60 s wall budget).
"""
import os

ENTRY = "I entangled my qubits with my to-do list, so now every task is both done and not done, and I feel great about all of it."

# The competition asks for one single line of comedy: one joke spoken by a
# quantum computer, or about superposition, entanglement or Schrodinger's
# cat. The judge weighs wit first, then originality, then a voice that
# suits a quantum computer, then how cleanly the line lands in one go.
# This line puts the quantum computer in the first person and lets
# entanglement do the work: linked qubits mean every task shares one
# state, done and not done at once, so the machine feels great about
# all of it. No explaining, no bolted-on pun, no cat-in-a-box cliche.
ENTRY_MAX_CHARS = 280


def main():
    # Self-check the competition gate before writing: UTF-8 text,
    # 1-280 characters, not only whitespace, a single line.
    assert 1 <= len(ENTRY) <= ENTRY_MAX_CHARS, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("."), "entry must end with a full stop"
    # The brief forbids explaining the joke: no "because" may sneak in.
    assert "because" not in ENTRY.lower(), "entry must not explain itself"
    # The line must name the quantum idea (entanglement, qubits) and the
    # turn (the to-do list sharing one done-and-not-done state).
    assert "entangled" in ENTRY, "entry must name entanglement"
    assert "qubits" in ENTRY, "entry must name qubits"
    assert "to-do list" in ENTRY, "entry must name the to-do list"
    here = os.path.dirname(os.path.abspath(__file__))
    # The grader runs the program with the repository mounted read-only and
    # sets MAKEFUN_OUTPUT_DIR to its writable output folder; honour it so
    # the run works both there and locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader reads /output as another user: the file must be readable
    # by anyone by the time the program exits.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
