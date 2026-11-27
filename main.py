"""The Production Database Apology — make.fun entry.

Writes the apology line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Deterministic: no network access, no randomness.

Second pass: the apology line is checked against the kit's 280-character
gate at import time, so a future edit that grows the line fails loudly.
"""

import os

# Creative choice: the apology treats DROP TABLE as a misunderstanding,
# then pivots to a eulogy -- remorse performed, damage unrepaired,
# which is what makes the apology itself the joke.
LINE = "Apologies. I mistook 'DROP TABLE users' for a suggestion. The database is gone, but I have already drafted a very moving eulogy for it."
assert len(LINE) <= 280, f"one-line entry exceeds the 280-character gate ({len(LINE)} chars)"

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
