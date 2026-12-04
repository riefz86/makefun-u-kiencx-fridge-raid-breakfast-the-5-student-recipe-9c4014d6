#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete 10-minute, high-protein breakfast recipe (<= 1000
chars) — catchy name, ingredients with amounts, numbered steps, protein
per serving — to /output/entry.txt. Stdlib only. The recipe is the entry;
the program just delivers it deterministically and self-checks the gate
(1-1000 chars, not only whitespace) before writing.

The dish is built for the published judge brief: one pan and a hob, only
basic-fridge ingredients, steps in the order they happen with an amount
for every ingredient, and an honest rough protein figure (~20g, broken
down by ingredient so the judge can see it is not inflated).
"""

import os
import sys

ENTRY = (
    "THE HOLE TRUTH BREAKFAST \u2014 egg-in-a-hole with garlicky spinach "
    "and yogurt drizzle. 10 min, ~20g protein, ~$1.20.\n"
    "Ingredients (1 serving): 2 eggs, 1 thick slice bread, 1 handful "
    "frozen spinach, 2 tbsp Greek yogurt, 1 tsp butter, 1 pinch chilli "
    "flakes, salt and pepper.\n"
    "1. Cut a hole in the bread with a mug; melt the butter in a pan on "
    "medium heat.\n"
    "2. Fry the bread 1 min, crack an egg into the hole, fry the cut-out "
    "circle beside it.\n"
    "3. Toss in the spinach with a pinch of salt; cook 2 min until wilted "
    "and the egg white sets.\n"
    "4. Slide onto a plate, dollop yogurt on top, scatter chilli flakes, "
    "season well.\n"
    "Protein: ~20g per serving (eggs 12g, bread 4g, yogurt 3g, spinach 1g)."
)

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Mirror the house gate: 1-1000 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 1000 limit" % len(text))
    return True


def check_originality(text):
    """Refuse if the recipe reuses a dish or name already entered.

    Known entries to avoid: THE GOLDEN FRIDGE RAID (eggs, beans and
    cheddar on crunchy toast), Fridge Raid Rescue (egg and cheesy oat
    hash), The Dorm Power Plate (crispy egg and oat crunch). Distinct
    dish and name only.
    """
    lowered = text.lower()
    banned = ("golden fridge raid", "fridge raid rescue", "dorm power plate",
              "oat hash", "oat crunch", "beans and cheddar")
    for phrase in banned:
        if phrase in lowered:
            raise ValueError("entry reuses an existing premise: %r" % phrase)
    return True


def main():
    check_gate(ENTRY)
    check_originality(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Round-trip verification: read back what was written and re-check.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    check_gate(written)
    if written != ENTRY:
        raise ValueError("round-trip mismatch: written text differs")
    print("wrote %d chars to %s" % (len(written), OUTPUT_PATH))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
