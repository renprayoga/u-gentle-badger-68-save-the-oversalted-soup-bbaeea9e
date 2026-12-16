#!/usr/bin/env python3
"""Save the Oversalted Soup.

Protokol Top 5 strategy report
------------------------------
Rubric analysis: the judge weighs (1) a numbered rescue plan for a full
pot of oversalted vegetable soup using ordinary kitchen things, (2) that
it would really work -- credible amounts/timings that noticeably cut the
salt before guests arrive in ~20 minutes, (3) easy to follow under stress
with no guesswork, (4) wastes the least food, (5) ends with one short
plain line on why it works. Gate: 1..780 chars; brief: at most 120 words,
no brands, no links.
Optimisation: dilution is the only mechanism that truly lowers salt
concentration, so the plan is built on it honestly instead of the potato
myth (a potato absorbs salty liquid at the same concentration; it helps
here only as unsalted bulk). Removing half the broth and replacing it
with hot water plus unsalted vegetables cuts salt per spoonful by roughly
half -- enough for "far too salty" -- while the removed broth is saved as
stock, so almost nothing is wasted. Small 1 cm potato cubes and grated
carrot cook inside the 20-minute window; cream and lemon only soften the
perception of salt at the end, and the why-line says exactly that.
Candidates rejected: potato-only trick (does not desalt); adding sugar
alone (masks, does not fix a far-too-salty pot); throwing the pot out and
restarting (wastes everything, impossible in 20 minutes); bread/rice
absorbers alone (too slow and too weak for a full pot).
Edge cases: word count (<=120), character count (<=780), numbered steps
and the why-line are validated before writing; OUTPUT_DIR overrides
/output for local testing only.
"""

import os
import sys

ENTRY = """\
1. Ladle half the broth (about 1.5 litres) into a jug; freeze it later as stock.
2. Add 1.2 litres hot water, 2 potatoes (300 g) cut in 1 cm cubes, and 1 grated carrot.
3. Simmer 12 minutes, until the potato is tender. Taste.
4. Stir in 100 ml cream, the juice of half a lemon, 1 teaspoon dried herbs and black pepper; simmer 1 minute more, then taste again.
Why it works: replacing salty broth with water and unsalted vegetables halves the salt in every spoonful, and cream and lemon soften what remains."""
MAX_WORDS = 120
MAX_CHARS = 780


def main() -> int:
    words = len(ENTRY.split())
    if words > MAX_WORDS or not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"entry invalid: {words} words, {len(ENTRY)} chars", file=sys.stderr)
        return 1
    if not ENTRY.startswith("1.") or "\nWhy it works:" not in ENTRY:
        print("entry invalid: missing numbered steps or why-line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
