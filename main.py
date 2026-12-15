ENTRY = """Kitchen Belle — 30.0 g inspired by La Vie Est Belle's public notes, not its formula. Need: 0.1 g scale, beaker, dark spray bottle.
Weigh in grams. Base: praline accord 1.2, vanilla 0.6, patchouli 0.3, tonka bean 0.3. Heart: iris 0.9, jasmine 0.6, orange blossom 0.6. Top: pear 0.9, blackcurrant 0.6. Oils total 6.0 g; add perfumer's alcohol 24.0 g = 30.0 g, a 20% eau de parfum.
Mix: weigh base into beaker first, then heart, then top, stirring after each. Add alcohol slowly, stir 1 minute till clear, funnel into bottle, cap it.
Macerate 14 days dark and cool, shaking daily; the alcohol edge softens as praline-vanilla rounds out. Rest 2 days, then spray: bright pear-blackcurrant, powdery iris, warm base.
Safety: patch-test a spray on your inner wrist, wait 24 hours, stop if it irritates."""

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
