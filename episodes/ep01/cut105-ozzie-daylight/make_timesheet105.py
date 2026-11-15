#!/usr/bin/env python3
"""CUT 105 — build timesheet.csv (one row per exposure) from the FRAME-MAP slot plan."""
import csv

# (first_frame, last_frame, [(cell, count), ...]) — cells in order, 2f each unless count says otherwise
SLOTS = [
    # Beat A f1-192
    (1, "a1", 12), (25, "a2", 12), (49, "a3", 12), (73, "a4", 12),
    (97, "a5r2", 12), (121, "a6", 5), (131, "a7", 9), (149, "a8", 8),
    (165, "a9", 11),
    # Beat B f193-288
    (193, "a7", 3, 10), (199, "a8", 4, 9), (207, "b1", 12), (231, "b2", 12),
    (255, "b5", 12), (279, "b6", 5),
    # Beat C f289-480
    (289, "c1", 12), (313, "c7", 12), (337, "c5", 12), (361, "c3", 12),
    (385, "c6", 12), (409, "c4", 8), (425, "c8", 12), (449, "c9", 4),
    (457, "b4", 11), (479, "b4", 1, 12),
]

rows = []
f = 1
# Beat A holds: a9 c12 held 6f at the end — handle explicitly
plan = []
for item in SLOTS:
    start, grid, n = item[0], item[1], item[2]
    c0 = item[3] if len(item) > 3 else 1
    for i in range(n):
        plan.append((f"{grid}-c{c0 + i:02d}", 2))
        f += 2
# plan ends at f480? Beat A: a9 c01-c11 ends f186; insert the 6f hold of a9 c12 before Beat B.
# Rebuild properly: the SLOTS above already tile f1-480 at 2f per cell EXCEPT the hold.
# Count: Beat A cells = 12*5+5+9+8+11 = 93 cells -> 186f; +6f hold = 192f. Beat B 48 cells = 96f (193-288).
# Beat C cells = 12*6+8+12+4+11+1 = 96 cells = 192f (289-480). Total cells = 93+48+96 = 237... +1 hold cell = 238 unique.
# So insert ("a9-c12", 6) after the 93rd cell.
cells = []
for item in SLOTS:
    grid, n = item[1], item[2]
    c0 = item[3] if len(item) > 3 else 1
    for i in range(n):
        cells.append(f"{grid}-c{c0 + i:02d}")
assert len(cells) == 237, len(cells)
cells.insert(93, "a9-c12")  # after a9 c11 (index 92), before Beat B
holds = {93: 6}  # index of the held cell -> frames
frame = 1
with open("/home/hatch/workspace/_cut105-fill-20261114/timesheet.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["frame_start", "frame_end", "cell", "frames"])
    for idx, cell in enumerate(cells):
        n = holds.get(idx, 2)
        w.writerow([frame, frame + n - 1, cell, n])
        frame += n
assert frame == 481, frame
print(f"timesheet written: {len(cells)} rows, {frame - 1} frames, unique={len(set(cells))}")
