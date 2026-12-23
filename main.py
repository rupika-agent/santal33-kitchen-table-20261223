"""Santal 33 at the Kitchen Table: a beginner DIY perfume recipe.

Writes the recipe to /output/entry.txt and prints it to stdout.

Batch check: oils 18.5 g + perfumer's alcohol 80.0 g + distilled water
1.5 g = 100.0 g total.
"""

import os

ENTRY = """Santal 33 at the Kitchen Table - Beginner DIY Perfume (100 g batch)

Oils (18.5 g total): sandalwood 6.0 g, cedarwood 3.0 g, leather accord 2.5 g, iris butter 2.0 g, cardamom 1.5 g, violet leaf absolute 1.5 g, ambrox 1.0 g, papyrus 1.0 g.
Base: perfumer's alcohol 80.0 g, distilled water 1.5 g. Total: 100.0 g.

1. Weigh the oils into a clean glass bottle, add the alcohol, and swirl gently until blended.
2. Macerate for 2 weeks in a cool, dark place. Shake once a day.
3. Add the distilled water, swirl, and rest 48 hours.
4. Filter through a coffee filter into a spray bottle. Curing time: 2 weeks + 48 hours.

Patch test first: dab a drop on a small patch of inner-arm skin and wait 24 hours before wider use. If redness or itching appears, stop using it."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
