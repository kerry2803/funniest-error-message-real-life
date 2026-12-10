"""Funniest Error Message for Real Life Wins — make.fun entry.

Writes one funny error message for an everyday human problem to
/output/entry.txt. Deterministic: the same bytes on every run.
"""

import os

ENTRY = "I spent twenty minutes looking for my keys while holding them in my hand: ERR_KEYS_NOT_FOUND."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read-back guard: the bytes on disk must equal the entry exactly.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt bytes differ from ENTRY"


if __name__ == "__main__":
    main()
