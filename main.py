"""make.fun text entry — Kitchen Perfumery: An Inspired-By Black Opium Recipe.

Writes one <=1000-char beginner DIY perfume recipe (grams, steps, maceration,
curing, patch-test safety) to /output/entry.txt for the house judge.
v2: tightened to fit the 1000-char gate with room to spare.
"""
import os
from pathlib import Path

RECIPE = """BLACK OPIUM "MIDNIGHT KITCHEN" inspired-by EDP, 30 ml

TOP: 3 g espresso powder steeped in 15 g perfumer's alcohol (strain after 2 h); 1.5 g pink pepper CO2. HEART: 2 g jasmine absolute, 2 g orange blossom absolute, 1.5 g ethyl-2-methylbutyrate (pear) at 10%. BASE: 4 g vanilla oleoresin, 2 g patchouli EO, 1.5 g cedar EO. Carrier: 167 g perfumer's alcohol + 2 g distilled water. Total ~200 g.

STEPS: 1) Dissolve coffee in alcohol, paper-filter. 2) Weigh every ingredient into an amber jar on a 0.01 g scale. 3) Add top accord last, seal, shake 30 s.

MACERATION: 3 weeks cool and dark, shaking daily the first week. CURING: 2 weeks more after filtering.

SAFETY: ~10% dilution, strong. Patch-test one drop on the inner forearm and wait 48 h for redness. Keep off broken skin, away from flame (~80% alcohol), and away from children and pets."""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(RECIPE.strip() + "\n", encoding="utf-8")
