"""Kitchen Belle: inspired-by La Vie Est Belle recipe entry.

Writes one short DIY perfume recipe (787 characters) to /output/entry.txt.
The 30.00 g batch is 20% fragrance oils (6.00 g) in perfumer's alcohol
(24.00 g); every note amount is a multiple of 0.10 g so a beginner can
weigh it on a 0.1 g kitchen scale, and the amounts sum exactly.
"""

import os

ENTRY = (
    "Kitchen Belle — inspired-by La Vie Est Belle, original 30.00 g batch, "
    "20% fragrance oils (0.1 g scale).\n"
    "Top: blackcurrant 0.60 g, pear 0.90 g. Heart: iris 0.80 g, jasmine "
    "0.70 g, orange blossom 0.60 g. Base: praline 1.00 g, vanilla 0.70 g, "
    "patchouli 0.40 g, tonka bean 0.30 g. Perfumer's alcohol 24.00 g. "
    "Oils = 6.00 g; total 30.00 g.\n"
    "Mix: tare a clean beaker. Weigh in base, heart, then top perfume "
    "oils/accords, stirring 30 seconds per layer. Add alcohol slowly, stir "
    "1 minute, funnel into a dark spray bottle, seal, date-label. Macerate "
    "14 days in a cool dark cupboard, shaking daily, so pear-blackcurrant "
    "sparkle settles over the iris heart and praline-vanilla base. Rest 2 "
    "days; spray.\n"
    "Safety: patch-test one spray on your inner elbow, wait 24 hours; do "
    "not use if your skin reacts."
)


NOTES = (
    "blackcurrant", "pear", "iris", "jasmine", "orange blossom",
    "praline", "vanilla", "patchouli", "tonka bean",
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert all(note in ENTRY for note in NOTES)
    assert ENTRY.rstrip().endswith("reacts.")  # patch-test note closes it
    oils = 0.60 + 0.90 + 0.80 + 0.70 + 0.60 + 1.00 + 0.70 + 0.40 + 0.30
    assert abs(oils - 6.00) < 1e-9
    assert abs(oils + 24.00 - 30.00) < 1e-9
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
