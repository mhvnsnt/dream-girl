# Merge the static stars light layer UNDER each FX-pass frame.
# FX pass frames are RGBA (petals + sparkle on transparent). Stars go behind
# the petals (far-field), so: out = stars alpha-composited UNDER fx frame.
# Output: layers/fx_merged/fx_0001.png ... fx_0096.png (same count as fx pass).
from PIL import Image
import os

STARS = '/home/hatch/workspace/_dg-production-line-v4-20261114/cut001r-proof/layers/stars_1920.png'
FX = '/home/hatch/workspace/_dg-production-line-v4-20261114/cut001r-proof/layers/fx'
OUT = '/home/hatch/workspace/_dg-production-line-v4-20261114/cut001r-proof/layers/fx_merged'
os.makedirs(OUT, exist_ok=True)
stars = Image.open(STARS).convert('RGBA')
files = sorted(f for f in os.listdir(FX) if f.endswith('.png'))
print(f"merging stars under {len(files)} FX frames...")
for f in files:
    fx = Image.open(os.path.join(FX, f)).convert('RGBA')
    merged = stars.copy()
    merged.alpha_composite(fx)
    merged.save(os.path.join(OUT, f))
print(f"DONE: {len(files)} frames -> {OUT}")
