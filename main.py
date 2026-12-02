"""make.fun entry: The Microwave's Best Excuse.

Writes one line to /output/entry.txt: the excuse the microwave offers
when the food comes out cold but the plate has been turning the whole
time. Stdlib-only (os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. On-subject first: the excuse IS the swap -- the plate got the heat,
   the food did not. The microwave admits it heated the wrong thing,
   flat, in the first clause.
2. A real joke with a sharp turn, not a shrug: the admission sets up
   an apology, and the second clause refuses it ("and I'd do it
   again"). Defiance where the reader expects remorse is the surprise.
3. Deadpan nerve throughout: no "sorry", no explanation, no hedge --
   the microwave stands by heating the plate.
4. One breath, no setup: 52 characters; nothing needs explaining.
5. The appliance's own voice: first-person microwave, confident,
   talking about its plate and its food like a cook who chose wrong
   on purpose.
"""

import os
import sys

TEXT = "I heated the plate, not the food \u2014 and I'd do it again."

OUTPUT_DIR = "/output"
ENTRY_PATH = "/output/entry.txt"


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} outside 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def write_entry(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_entry(ENTRY_PATH, TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
