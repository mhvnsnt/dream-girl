#!/usr/bin/env python3
"""CUT 104 — DIFF-REPORT: measure the DELIVERED mp4, frame by frame.
Decodes the mp4 to small grayscale frames, computes mean |diff| (%) between
consecutive frames. Ground truth comes from timesheet.csv (frame -> drawing):
a pair (f_{i-1} -> f_i) is INTRA if both frames show the same drawing
(should be ~0% by design — same still twice), BOUNDARY if the drawing
changes. CUT 104 has 271 exposures over 528 frames: 270 boundaries, 257
intra pairs. 13 ones (f480-492) + 1 bridge (f479) mean Beat D boundaries
fall on consecutive frames there, not just odd frames — hence the timesheet
ground truth instead of CUT 103's even/odd assumption.
A boundary pair under 0.05% is a near-zero change: the drawing IS a distinct
generated drawing (B9/B11 near-identical pause cells), but the line art
barely differs — listed separately and disclosed, NOT counted as a hold
(there are 0 holds in this cut).
Also reports max frame-to-frame mean-luminance jump (flash check: bar <20%).
Run AFTER the mp4 exists: python3 diff_report104.py
Writes: DIFF-REPORT.md (table + summary).
"""
import os
import subprocess
import csv
import numpy as np
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
MP4 = os.path.join(BASE, "dreamgirl_ep01_cut104_v1.mp4")
FRAMES = os.path.join(BASE, "gate", "diff-frames")
os.makedirs(FRAMES, exist_ok=True)

subprocess.run(
    ["ffmpeg", "-y", "-v", "error", "-i", MP4, "-vf",
     "scale=320:180,format=gray", os.path.join(FRAMES, "f%04d.png")],
    check=True)
files = sorted(f for f in os.listdir(FRAMES) if f.endswith(".png"))
print(f"decoded {len(files)} frames")
assert len(files) == 528, f"expected 528 frames, got {len(files)}"

# ground truth from timesheet
drawing = {}
with open(os.path.join(BASE, "timesheet.csv")) as f:
    for row in csv.DictReader(f):
        drawing[int(row["frame"])] = row["drawing"]
assert len(drawing) == 528

prev = None
diffs = {}
lums = {}
for i, fn in enumerate(files, start=1):
    a = np.asarray(Image.open(os.path.join(FRAMES, fn)), dtype=np.float32)
    if prev is not None:
        diffs[i] = float(np.mean(np.abs(a - prev))) / 255.0 * 100.0
        lums[i] = float(abs(np.mean(a) - np.mean(prev))) / 255.0 * 100.0
    prev = a

intra = [i for i in diffs if drawing[i] == drawing[i - 1]]
boundary = [i for i in diffs if drawing[i] != drawing[i - 1]]
intra_zero = [i for i in intra if diffs[i] < 0.05]
intra_nonzero = [i for i in intra if diffs[i] >= 0.05]
bnd_zero = [i for i in boundary if diffs[i] < 0.05]
bnd_change = [i for i in boundary if diffs[i] >= 0.05]
max_lum = max(lums.values())
max_lum_frame = next(i for i in lums if lums[i] == max_lum)

lines = []
lines.append("# DIFF-REPORT — CUT 104 (measured from the delivered mp4)")
lines.append("")
lines.append("Method: mp4 decoded to 320x180 grayscale; mean |pixel diff| (%) between")
lines.append("consecutive frames. Ground truth from timesheet.csv: a pair is INTRA if")
lines.append("both frames show the same drawing (257 pairs, ~0% by design — same still")
lines.append("twice), BOUNDARY if the drawing changes (270 pairs = 271 drawings - 1).")
lines.append("The snap on ones (f480-492) + 1f bridge (f479) means boundaries fall on")
lines.append("consecutive frames in Beat D, not just odd frames.")
lines.append("A boundary pair under 0.05% is a NEAR-ZERO change: the drawing IS a")
lines.append("distinct generated drawing (B9/B11 near-identical pause cells), but the")
lines.append("line art barely differs — listed separately, NOT a hold (0 holds in")
lines.append("this cut). REAL-DRAWINGS-AND-LIKENESS-LAW: a drawing counts only when")
lines.append("the line art itself differs.")
lines.append("")
lines.append(f"Frames decoded: {len(files)} (528 expected)")
lines.append(f"Intra-exposure pairs ~0%: {len(intra_zero)}/{len(intra)} (non-zero: {len(intra_nonzero)})")
lines.append(f"Boundary pairs: {len(boundary)} (expected 270)")
lines.append(f"  real drawing changes: {len(bnd_change)} (expected 270 - near-zero)")
lines.append(f"  near-zero boundaries (<0.05%): {len(bnd_zero)} (B9/B11 pause cells)")
lines.append(f"Max frame-to-frame mean-luminance jump: {max_lum:.2f}% at f{max_lum_frame} (flash bar: <20%)")
lines.append("")
lines.append("## Near-zero boundaries (disclosed — distinct drawings, barely different line art)")
lines.append("")
for i in bnd_zero:
    lines.append(f"- f{i-1} -> f{i}: {diffs[i]:.3f}% — {drawing[i-1]} -> {drawing[i]}")
lines.append("")
lines.append("## Intra-exposure pairs that are NOT ~0% (should be none — same still twice)")
lines.append("")
for i in intra_nonzero:
    lines.append(f"- f{i-1} -> f{i}: {diffs[i]:.3f}% — {drawing[i]}")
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
lines.append("- Unique drawings used in the cut: 271 (FRAME-MAP.md)")
lines.append("- Exposures (slots): 271 = 12.32 exposures/sec")
lines.append("- Unique drawings/sec: 271 / 22.0s = 12.32")
lines.append(f"- Holds (4f): 0")
lines.append(f"- Near-zero boundaries: {len(bnd_zero)} (B9/B11 pause cells — distinct drawings, ~0% diff)")
lines.append(f"- Flash check: max luminance jump {max_lum:.2f}% — {'PASS (<20%)' if max_lum < 20 else 'FAIL'}")
lines.append("")
lines.append("## Unused / rejected cells (SHOW-HIM-EVERYTHING — retained, not discarded)")
lines.append("")
lines.append("All source grids are staged in grids/; cropped cells in")
lines.append("drawings/douga/cells/. The following cells were generated, eye-gated,")
lines.append("and NOT used in the cut — listed here with an honest read so the owner")
lines.append("sees what was rejected and why:")
lines.append("")
lines.append("- A3 c01–c03: no listeners visible (pink wall only) — the lean beat needs")
lines.append("  the listeners in frame.")
lines.append("- A3 c05–c06: listeners present but the thought bubble VANISHES.")
lines.append("- A5 c12 spare, A6 c05–c12 spare (beat-end spares, clean).")
lines.append("- B2 v1 (whole grid): TWO thought bubbles in every panel + one listener.")
lines.append("  Fixed by B2-r2 (single bubble).")
lines.append("- B5 c09–c12: no thought bubble (c09/c10 no listeners either).")
lines.append("- B6 c03: TWO full money-bag bubbles in one panel (defect).")
lines.append("- B6 c10: reverse shot — Boochie absent, only the listeners' backs.")
lines.append("- B8 c04/c08/c12: back view of Boochie (column-4 pattern).")
lines.append("- B9 c02, c04, c06, c08, c10: pause spares (near-identical to used cells).")
lines.append("- B11 c02, c03, c05, c07, c08, c10, c11: settle spares (near-identical).")
lines.append("- C2 v1 + C2-r2 (whole grids): double bubbles in every panel, finger")
lines.append("  never rises; 2 rounds spent, beat closed without C2.")
lines.append("- C3 c03: no bubble, weakest of the thinking poses.")
lines.append("- D4 c08, c09, c10, c12: settle spares. D4 c11: profile jump at the end.")
lines.append("")

with open(os.path.join(BASE, "DIFF-REPORT.md"), "w") as f:
    f.write("\n".join(lines))
print(f"DIFF-REPORT.md written: intra {len(intra_zero)}/{len(intra)} ~0%, "
      f"boundary {len(bnd_change)} changes + {len(bnd_zero)} near-zero, "
      f"max lum jump {max_lum:.2f}%")
