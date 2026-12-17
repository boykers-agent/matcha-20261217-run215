"""Perfect iced matcha latte in grams: precise ratios, whisking, layering."""

import os

ENTRY = """Perfect Iced Matcha Latte (grams, no guesswork)

Ingredients:
- 4 g ceremonial-grade matcha
- 40 g water at 75°C (167°F)
- 10 g honey or simple syrup
- 150 g cold whole milk (or oat milk)
- 80 g ice cubes

Method:
1. Sift the matcha into a bowl so no clumps survive.
2. Add the 40 g water and whisk in a fast W motion for 20 seconds, until glossy with fine foam.
3. Stir in the sweetener while the matcha is warm so it fully dissolves.
4. Fill a glass with ice, pour in the milk, then slowly pour the matcha over the back of a spoon so it layers green-on-white.
5. Stir once before drinking.

Ratio tip: keep matcha-to-water at 1:10 and never use boiling water — above 80°C the matcha turns bitter and the sweet, grassy flavor disappears."""


def main():
    assert "4 g" in ENTRY and "75°C" in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()
