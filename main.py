"""One Pound, One Perfect Banana Cake entry.

A complete classic banana cake from one pound each of flour, butter, sugar, eggs and very ripe bananas — grams, timings, two variations, three tips.

The entry is fixed and deterministic: the same text is produced on
every run, with no randomness, no time dependence, no network access,
and no file reads.
"""

import os
import sys

ENTRY_TEXT = "One-Pound Banana Cake — 1 lb (454g) each: plain flour, soft butter, caster sugar, eggs (about 8, beaten), very ripe bananas (about 4, skins black). Heat oven to 180°C (160°C fan). Butter and line a 23cm round tin. Beat butter and sugar 4 minutes until pale. Mash bananas with a fork, leaving a few lumps. Beat in eggs one at a time, then bananas. Fold in flour in two goes — stop the second you can't see flour. Pour in, level the top, bake 50–55 minutes until a skewer comes out with damp crumbs, not batter. Cool 10 minutes in the tin, then on a rack. The crumb stays custardy-soft, the top smells like banana bread crossed with toffee. Variations: fold in 100g dark chocolate chunks; or swap 50g flour for cocoa and add a pinch of cinnamon. Tips: 1) Black-skinned bananas only — underripe ones bake dry and bland. 2) Don't overmix once the flour's in, or the crumb turns tough and dry. 3) Bake on the middle shelf and don't open the door before 40 minutes, or it sinks in the middle."


def build_entry():
    """Return the fixed entry text."""
    return ENTRY_TEXT


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    entry = build_entry()
    if not entry or not entry.strip():
        print("error: entry must not be empty", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single paragraph", file=sys.stderr)
        return 1
    if not (1 <= len(entry) <= 1000):
        print("error: entry must be 1-1000 characters", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    # Write exactly the entry text to /output/entry.txt (UTF-8, no trailing newline).
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
