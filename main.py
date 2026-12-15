#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe.

Writes the 50g beginner recipe (780 characters) to /output/entry.txt.
"""
import os

ENTRY = """La Vie, From My Kitchen — inspired-by blend, 50g
Use a 0.1g scale and skin-safe oils.
Top: blackcurrant 0.5g, pear 1.5g — tart sparkle, ripe fruit.
Heart: iris 1.0g, jasmine 1.5g, orange blossom 1.0g — powdery petals.
Base: praline 1.5g, vanilla 1.0g, patchouli 0.5g, tonka bean 1.5g — warm sweetness.
Plus perfumer's alcohol 40.0g. Total: 50.0g.
1. Tare a clean glass spray bottle on the scale. Add alcohol, then base, heart and top oils, taring before each; swirl 10 seconds per layer.
2. Cap, shake 30 seconds, label with the date.
3. Macerate 14 days in a dark cupboard, shaking 5 seconds daily. Rest 2 days; spray a strip: pear-cassis sparkle, iris-jasmine heart, praline-vanilla glow.
Patch test: dab a drop inside your elbow, wait 24 hours, and use only if skin stays calm."""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
