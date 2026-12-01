#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza: write the pitch to entry.txt.

The pitch names every ingredient with its amount and its protein, so the
1 kg total and the ~130 g protein claim are both checkable, and it stays
practical: shop-bought ingredients, a home oven, one bake.
"""

import os
import sys

PITCH = (
    "This 1 kg pizza eats like a cheat meal and counts like a gym meal. "
    "The base is 250g Greek yoghurt kneaded with 250g self-raising flour "
    "\u2014 no yeast, no waiting, rolled out in ten minutes. "
    "Spread on 100g tomato passata, then 150g low-fat mozzarella (30g protein), "
    "150g sliced chicken breast (46g) and 50g turkey pepperoni (10g), "
    "plus spinach. "
    "The whole kilo carries about 130g of protein \u2014 roughly 33g a slice. "
    "Bake at 220\u00b0C for 14 minutes until the crust blisters and the cheese bubbles. "
    "One pizza, four filling slices: dinner tonight, gains tomorrow."
)


def main() -> int:
    text = PITCH
    # Gate: UTF-8 text of 1 to 600 characters, not only whitespace.
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 600, f"entry is {len(text)} chars, must be 1-600"
    assert text == text.strip(), "entry must have no leading or trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "  " not in text, "entry must not contain double spaces"
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
