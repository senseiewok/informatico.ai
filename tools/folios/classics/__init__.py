"""Cult Classics: standalone special features (CC.xx), one page each, no shelf until a second one earns it.

Since 2026-11-29 they live under their pillar (not under /classics/): the Golf GTI and the MINI JCW in /engineering/,
La Sagrada Familia in /architecture/. SPECIAL_FEATURES maps each slug to its pillar. They are pages with a Spanish twin,
but they are not folios: tests and tools that count or check folios skip them, and tests of special features use this map.
"""

SPECIAL_FEATURES = {"golf-gti": "engineering", "mini-jcw": "engineering", "sagrada-familia": "architecture"}

