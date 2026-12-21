#!/usr/bin/env python3
"""Write a short inspired-by perfume recipe to /output/entry.txt."""

import os

ENTRY = """Good Girl, Inspired - Kitchen Perfume (30 g)

Use cosmetic-grade, skin-safe oils/extracts; follow supplier limits. Weigh on a 0.1 g scale into a clean, dry glass bottle:
24.0 g perfumer's alcohol (unscented)
1.2 g vanilla extract
1.0 g tonka bean extract
0.9 g tuberose oil
0.8 g jasmine sambac oil
0.7 g coffee extract
0.7 g cacao extract
0.7 g almond fragrance oil
Total 30.0 g: sweet almond, tonka and vanilla base; coffee and cacao middle; bright tuberose and jasmine sambac heart.

1. Add alcohol, then vanilla, tonka, almond and cacao; swirl to blend. Stir in coffee, then tuberose and jasmine sambac last. Cap; shake gently 30 seconds.
2. Macerate sealed, labelled, in a cool dark cupboard for 21 days; shake daily in week one, then weekly. Let any sediment settle and pour off the perfume.
3. Safety: flammable - keep from flames and children, never ingest, avoid eyes and broken skin. Patch-test one drop on the inner elbow, 24 hours; do not use if redness, itching or burning occurs.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
