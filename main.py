"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Writes one short DIY perfume recipe (built only from the fragrance's
public notes) to /output/entry.txt. Amounts sum to a 30 g batch and
every ingredient is weighable on a 0.1 g kitchen scale.
"""

ENTRY = """Kitchen-Table La Vie — 30 g eau de parfum, inspired-by, not the original formula.
Weigh into a glass bottle, base first: praline fragrance oil 2.0 g, vanilla oleoresin 1.0 g, patchouli 0.5 g and tonka bean 0.5 g (both 10% dilutions in alcohol); heart: orris (iris) butter 0.5 g, jasmine absolute 0.5 g, neroli (orange blossom) oil 0.5 g; top: pear fragrance oil 0.5 g, blackcurrant bud 0.5 g (10% dilution). Warm the bottle in water, swirl until the orris melts, add perfumer's alcohol 23.5 g, cap and shake 1 minute.
Macerate 14 days in the dark, shaking daily, so the fruity top settles over the powdery iris heart and warm praline-vanilla base. Chill overnight; paper-filter if cloudy.
Patch test: dab a little inside your elbow, wait 24 hours, and do not wear it if your skin reacts."""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
