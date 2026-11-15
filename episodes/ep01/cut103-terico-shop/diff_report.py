#!/usr/bin/env python3
"""CUT 103 — DIFF-REPORT: measure the DELIVERED mp4, frame by frame.
Decodes the mp4 to small grayscale frames, computes mean |diff| (%) between
consecutive frames.
TWOS LOGIC: every exposure is 2 frames of the SAME drawing, so the pair
INSIDE an exposure (f1->f2, f3->f4, ...) is ~0% by design (216 such pairs).
A drawing change happens at an exposure BOUNDARY (f2->f3, f4->f5, ...):
215 boundaries, of which exactly 5 are HOLDS (same drawing held 4f instead
of 2f) and 210 are real drawing changes (211 unique drawings - 1).
A drawing counts only when the line art itself differs
(REAL-DRAWINGS-AND-LIKENESS-LAW). A boundary pair under 0.05% is a HOLD,
not a drawing.
Also reports max frame-to-frame mean-luminance jump (flash check: v4 bar <20%).
Run AFTER the mp4 exists: python3 diff_report.py
Writes: DIFF-REPORT.md (table + summary).
"""
import os
import subprocess
import numpy as np
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
MP4 = os.path.join(BASE, "dreamgirl_ep01_cut103_v4.mp4")
FRAMES = os.path.join(BASE, "gate", "diff-frames")
os.makedirs(FRAMES, exist_ok=True)

subprocess.run(
    ["ffmpeg", "-y", "-v", "error", "-i", MP4, "-vf",
     "scale=320:180,format=gray", os.path.join(FRAMES, "f%04d.png")],
    check=True)
files = sorted(f for f in os.listdir(FRAMES) if f.endswith(".png"))
print(f"decoded {len(files)} frames")
assert len(files) == 432, f"expected 432 frames, got {len(files)}"

prev = None
diffs = {}  # frame i -> mean|diff|% of pair (f_{i-1} -> f_i)
lums = {}
for i, fn in enumerate(files, start=1):
    a = np.asarray(Image.open(os.path.join(FRAMES, fn)), dtype=np.float32)
    if prev is not None:
        diffs[i] = float(np.mean(np.abs(a - prev))) / 255.0 * 100.0
        lums[i] = float(abs(np.mean(a) - np.mean(prev))) / 255.0 * 100.0
    prev = a

# intra-exposure pairs: i even (f1->f2 is pair ending at f2, f3->f4 ends at f4...)
intra = [i for i in diffs if i % 2 == 0]
# boundary pairs: i odd (f2->f3 ends at f3, f4->f5 ends at f5...)
boundary = [i for i in diffs if i % 2 == 1]
intra_zero = [i for i in intra if diffs[i] < 0.05]
intra_nonzero = [i for i in intra if diffs[i] >= 0.05]
bnd_zero = [i for i in boundary if diffs[i] < 0.05]
bnd_change = [i for i in boundary if diffs[i] >= 0.05]
max_lum = max(lums.values())
max_lum_frame = next(i for i in lums if lums[i] == max_lum)

lines = []
lines.append("# DIFF-REPORT — CUT 103 (measured from the delivered mp4)")
lines.append("")
lines.append("Method: mp4 decoded to 320x180 grayscale; mean |pixel diff| (%) between")
lines.append("consecutive frames. Twos: each exposure is 2 frames of the same drawing,")
lines.append("so intra-exposure pairs (f1->f2, f3->f4, ...) are ~0% by design (216).")
lines.append("Drawing changes happen at exposure boundaries (f2->f3, f4->f5, ...): 215")
lines.append("boundaries = 210 real changes + 5 holds. A boundary pair under 0.05% is")
lines.append("a HOLD (same drawing, no new line art) — NOT counted as a drawing.")
lines.append("REAL-DRAWINGS-AND-LIKENESS-LAW: a drawing counts only when the line art")
lines.append("itself differs.")
lines.append("")
lines.append(f"Frames decoded: {len(files)} (432 expected)")
lines.append(f"Intra-exposure pairs ~0%: {len(intra_zero)}/216 (expected 216; non-zero: {len(intra_nonzero)})")
lines.append(f"Boundary pairs: {len(boundary)} (expected 215)")
lines.append(f"  real drawing changes: {len(bnd_change)} (expected 210 = 211 unique - 1)")
lines.append(f"  holds (boundary ~0%): {len(bnd_zero)} (expected 5)")
lines.append(f"Max frame-to-frame mean-luminance jump: {max_lum:.2f}% at f{max_lum_frame} (flash bar: <20%)")
lines.append("")
lines.append("## Holds (disclosed, boarded — NOT drawings)")
lines.append("")
for i in bnd_zero:
    lines.append(f"- f{i-1} -> f{i}: {diffs[i]:.3f}% — hold")
lines.append("")
lines.append("## Boundary drawing-change pairs (f_{i-1} -> f_i, mean diff %)")
lines.append("")
lines.append("| frame | diff % | frame | diff % | frame | diff % |")
lines.append("|---|---|---|---|---|---|")
triples = [bnd_change[i:i + 3] for i in range(0, len(bnd_change), 3)]
for t in triples:
    cells = []
    for i in t:
        cells.append(f"f{i}")
        cells.append(f"{diffs[i]:.2f}")
    while len(cells) < 6:
        cells.append("")
    lines.append("| " + " | ".join(cells) + " |")
lines.append("")
lines.append("## Counts")
lines.append("")
lines.append(f"- Unique drawings used in the cut: 211 (FRAME-MAP.md)")
lines.append(f"- Exposures (slots on twos): 216 = 12.0 exposures/sec")
lines.append(f"- Unique drawings/sec: 211 / 18.0s = 11.72")
lines.append(f"- Holds: {len(bnd_zero)} (K2 4f beat-end settle; b7 c12, b6 c12, b6 c11, b8 c12 phrase/boundary holds)")
lines.append(f"- Flash check: max luminance jump {max_lum:.2f}% — {'PASS (<20%)' if max_lum < 20 else 'FAIL'}")
with open(os.path.join(BASE, "DIFF-REPORT.md"), "w") as f:
    f.write("\n".join(lines) + "\n")
print(f"intra ~0%: {len(intra_zero)}/216 (non-zero: {len(intra_nonzero)})")
print(f"boundary changes: {len(bnd_change)} (expected 210)  holds: {len(bnd_zero)} (expected 5)")
print(f"max lum jump: {max_lum:.2f}% @f{max_lum_frame}")
print("boundary holds:", [(i, round(diffs[i], 3)) for i in bnd_zero])
print("intra non-zero:", [(i, round(diffs[i], 3)) for i in intra_nonzero][:20])
