"""Funniest Late Excuse: one sentence, written to the make.fun output file.

The program holds a single excuse string and drops it, exactly as-is,
into $MAKEFUN_OUTPUT_DIR/entry.txt: one line, no trailing newline,
107 characters, inside the competition's 199-character gate.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late — a goose took me hostage in the park and only "
    "released my shoe in exchange for my sandwich."
)

LIMIT = 199


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    if not (1 <= len(EXCUSE) <= LIMIT):
        print(f"excuse is {len(EXCUSE)} chars, outside 1..{LIMIT}", file=sys.stderr)
        return 1
    if EXCUSE.strip() == "" or "\n" in EXCUSE:
        print("excuse must be a single non-blank line", file=sys.stderr)
        return 1
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != EXCUSE:
        print("round-trip check failed: entry.txt differs from the excuse", file=sys.stderr)
        return 1
    print(f"wrote {len(EXCUSE)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
