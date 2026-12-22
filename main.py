#!/usr/bin/env python3
"""Kitchen perfumery entry: a small J'adore-inspired bouquet blend.

Writes the recipe text to entry.txt inside OUTPUT_DIR (default /output),
after checking it fits the competition's character gate.
"""

import os
import sys

# The recipe itself, composed for one 10 ml bottle.
RECIPE = (
    "Sunlit Bouquet - a J'adore-inspired kitchen blend for one 10 ml bottle.\n"
    "\n"
    "Base: white musk 6 drops, vanilla 4, cedarwood 3, blackberry 2.\n"
    "Heart: jasmine 6, lily-of-the-valley 4, tuberose 4, freesia 3, "
    "rose 3, orchid 2, plum 2, violet 2.\n"
    "Top: pear 4, melon 3, magnolia 3, peach 3, mandarin 4, bergamot 4.\n"
    "\n"
    "Mixing: drip the base notes into the bottle first and swirl slowly, "
    "then add the heart flowers and swirl again. Finish with the bright "
    "top notes, fill the rest with perfumer's alcohol, cap it, and shake "
    "for ten seconds.\n"
    "\n"
    "Leave the sealed bottle in a dark cupboard for two weeks, giving it "
    "one shake a day, so the bouquet softens into the warm musk. Before "
    "wearing, dab a drop on your inner wrist and wait a full day; if the "
    "skin reddens or itches, do not use it. It wears like ripe fruit "
    "resting on white flowers - warm and clean, never heavy."
)

CHAR_LIMIT = 900


def main() -> int:
    count = len(RECIPE)
    if count == 0 or count > CHAR_LIMIT:
        print(f"entry length {count} is outside 1..{CHAR_LIMIT}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print(f"wrote {count} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
