#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Entry for make.fun competition
u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.

The program writes one short, warm letter to /output/entry.txt.
Gate: UTF-8 text of 1-700 characters, not only whitespace.
No network, no secrets, no input files, no randomness.
"""

import os

LETTER = (
    "Hey. That hollow feeling \u2014 the refresh that changes nothing, "
    "the voice calling you stupid. I know it. You're not. "
    "The money's gone. You're still here. "
    "And here's the one thing to keep: the person who told you about it "
    "wasn't lying \u2014 they just weren't the one who'd lose the money. "
    "Never take a tip from someone who doesn't share the loss. "
    "You're wiser tonight than you were this morning. "
    "We'll go again \u2014 slower, with both eyes open."
)

# The gate: 1-700 characters of UTF-8 text, not only whitespace.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 700


def validate(text: str) -> None:
    """Fail hard (exit, never a silent bad write) when the gate is missed."""
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise SystemExit(
            f"gate failed: letter is {len(text)} chars, "
            f"gate is {GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("gate failed: letter is only whitespace")


validate(LETTER)


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    # Byte-exact re-read verification: what we wrote is what the gate sees.
    # Any mismatch fails hard instead of leaving a bad file behind.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != LETTER:
        raise SystemExit(
            f"verification failed: {path} ({len(back)} chars) "
            f"does not match LETTER ({len(LETTER)} chars)"
        )
    print(f"Wrote {path}: {len(LETTER)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
