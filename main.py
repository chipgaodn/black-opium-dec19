import os

ENTRY = """Midnight Coffee, Kitchen Edition - 30g inspired-by blend (not the original)

Top: pear accord 0.4g, pink pepper oil 0.2g.
Heart: coffee absolute 1.2g, jasmine absolute 0.7g, orange blossom absolute 0.6g.
Base: vanilla oleoresin 1.0g, patchouli oil 0.5g, cedarwood oil 0.4g.
Perfumer's alcohol 25.0g. Total 30.0g.

1. Weigh the alcohol into a clean glass jar on a kitchen scale (0.1g steps). Stir in base, then heart, then top, 10 seconds each; shake 30 seconds. A little cloudiness from the absolutes is normal and settles.
2. Seal, label with the date, and macerate 14 days in a dark, cool cupboard, shaking gently once a day.
3. Chill 2 hours, pour through a coffee filter into a spray bottle, then rest 48 hours before first wear.

Patch test: dab one drop inside your elbow, wait 24 hours, and stop if it itches or reddens. Never spray broken skin or near eyes; keep away from flames.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
