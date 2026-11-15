#!/usr/bin/env python3
"""CUT 112 — build framemap.py + timesheet.csv from the slot plan.

240 drawings over 480f (20s @24fps), all on twos, 0 holds.
12.00 unique/sec exactly.

Slot plan (from CHECKPOINT.md):
  Beat A f1-288 (144): K1 + A1 12, A2-r2 12, A3 8, A13 12, A5 12, A6-v1 12,
    A7 8, A14 12, A8 8, A9 12, A10 12, A11 8, A12 8, A15 7 (drop r2c4).
  Beat B f289-432 (72): K2 + B1 11 (drop r3c4, identical cells), B3 8
    (skip r2c2 tablet-zoom), B2 16 (rows 1-2 phone+chin, rows 3-4 face-down),
    B4 12, B6 12, B7 12.
  Beat C f433-480 (24): K3 + C1 12, C2 11 (drop r3c4).
Spares (NOT slotted): A2-v1 (8), A4 (8), A6-r2 (12), A15-r2c4 (1),
  B1-r3c4 (1), B3-r2c2 (1, tablet-zoom), B5 (16, face-forward, Beat C spare),
  C2-r3c4 (1).
"""
import os, csv

W = os.path.dirname(os.path.abspath(__file__))

K1 = "keys/media-generation-key-k1-f001-phone-cu-0-7e1f9802-046b-406b-a8f6-56e0bd68a7e0.webp"
K2 = "keys/media-generation-key-k2-f289-tilt-start-0-6f282a71-a6a6-4c8e-9b15-60eac00f3dd7.webp"
K3 = "keys/media-generation-key-k3-f433-face-start-0-cf4a4154-7b91-4bd6-aae1-5c5338923492.webp"

# (rows, cols) per grid stem — must match crop_grids.py LAYOUT.
LAYOUT = {
    "a1-phone-1000": (3, 4), "a2-phone-1012-r2": (3, 4),
    "a3-phone-1024": (2, 4), "a13-topup-1030": (3, 4),
    "a5-phone-1048": (3, 4), "a6-phone-1060": (3, 4),
    "a7-phone-1072": (2, 4), "a14-topup-1076": (3, 4),
    "a8-phone-1084": (2, 4), "a9-phone-1096": (3, 4),
    "a10-phone-1108": (3, 4), "a11-phone-1120": (2, 4),
    "a12-phone-1132": (2, 4), "a15-topup-1144": (2, 4),
    "b1-tilt-start": (3, 4), "b3-tilt-mid2": (3, 3),
    "b2-tilt-mid": (4, 4), "b4-tilt-late": (3, 4),
    "b6-tilt-face": (3, 4), "b7-tilt-face2": (3, 4),
    "c1-face-grin": (3, 4), "c2-face-hold": (3, 4),
}

# (stem, n_cells, skip_set) in slot order. n_cells = how many to take from
# reading order (skips removed first, then take the first n_cells).
PLAN = [
    ("KEY", K1, "A"),
    ("a1-phone-1000", 12, set(), "A"),
    ("a2-phone-1012-r2", 12, set(), "A"),
    ("a3-phone-1024", 8, set(), "A"),
    ("a13-topup-1030", 12, set(), "A"),
    ("a5-phone-1048", 12, set(), "A"),
    ("a6-phone-1060", 12, set(), "A"),
    ("a7-phone-1072", 8, set(), "A"),
    ("a14-topup-1076", 12, set(), "A"),
    ("a8-phone-1084", 8, set(), "A"),
    ("a9-phone-1096", 12, set(), "A"),
    ("a10-phone-1108", 12, set(), "A"),
    ("a11-phone-1120", 8, set(), "A"),
    ("a12-phone-1132", 8, set(), "A"),
    ("a15-topup-1144", 7, set(), "A"),
    ("KEY", K2, "B"),
    ("b1-tilt-start", 11, set(), "B"),
    ("b3-tilt-mid2", 8, {(2, 2)}, "B"),   # r2c2 = tablet-zoom outlier
    ("b2-tilt-mid", 16, set(), "B"),
    ("b4-tilt-late", 12, set(), "B"),
    ("b6-tilt-face", 12, set(), "B"),
    ("b7-tilt-face2", 12, set(), "B"),
    ("KEY", K3, "C"),
    ("c1-face-grin", 12, set(), "C"),
    ("c2-face-hold", 11, set(), "C"),
]

def grid_cells(stem, n, skip):
    rows, cols = LAYOUT[stem]
    allc = [(r, c) for r in range(1, rows + 1) for c in range(1, cols + 1)
            if (r, c) not in skip]
    assert len(allc) >= n, f"{stem}: only {len(allc)} cells after skip, need {n}"
    return allc[:n]

def main():
    drawings = []   # (start_frame, source, beat)
    frame = 1
    for item in PLAN:
        if item[0] == "KEY":
            _, src, beat = item
            drawings.append((frame, src, beat))
            frame += 2
            continue
        stem, n, skip, beat = item
        for (r, c) in grid_cells(stem, n, skip):
            src = f"cells/{stem}/{stem}-r{r}c{c}.png"
            drawings.append((frame, src, beat))
            frame += 2
    assert len(drawings) == 240, f"expected 240 drawings, got {len(drawings)}"
    assert frame - 2 == 479, f"last start should be 479, got {frame - 2}"
    # every source must exist on disk
    for f, src, _ in drawings:
        p = os.path.join(W, src)
        assert os.path.exists(p), f"missing source: {src}"
    assert len(set(s for _, s, _ in drawings)) == 240, "duplicate sources"
    # write framemap.py
    lines = []
    lines.append('"""CUT 112 — frame map. Source of truth for assembly.\n')
    lines.append('240 drawings slotted over 480f (20s @24fps). 240 unique = 12.00/sec.')
    lines.append('0 holds (all twos).')
    lines.append('Spares (generated, eye-gated, NOT slotted): A2-v1 (8), A4 (8),')
    lines.append('A6-r2 (12), A15-r2c4 (1), B1-r3c4 (1), B3-r2c2 (1, tablet-zoom),')
    lines.append('B5 (16, face-forward, Beat C spare), C2-r3c4 (1).')
    lines.append('Keys: K1 f001, K2 f289, K3 f433.')
    lines.append('Beats: A phone f001-288 (twos, 144), B tilt f289-432 (twos, 72),')
    lines.append('C face f433-480 (twos, 24).')
    lines.append('Tilt is STEPPED (phone+chin -> phone+chin closer -> face looking')
    lines.append('down -> face forward); the reframing lives in the drawings, not a')
    lines.append('pan over a still. Digit drift disclosed (see CHECKPOINT.md).')
    lines.append('SFX: phone blips f96-288 (synth stand-in). Voice: NONE.')
    lines.append('"""\n# (start_frame_1indexed, source_path_relative_to_workdir)')
    lines.append('DRAWINGS = [')
    beat = None
    for f, src, b in drawings:
        if b != beat:
            beat = b
            lines.append(f'    # ---- Beat {b} ----')
        lines.append(f'    ({f}, "{src}"),')
    lines.append(']\n')
    lines.append('TOTAL_FRAMES = 480')
    lines.append('FPS = 24\n')
    lines.append('def validate():')
    lines.append('    assert DRAWINGS[0][0] == 1, "first drawing must start at f1"')
    lines.append('    assert len(DRAWINGS) == 240, f"expected 240 unique drawings, got {len(DRAWINGS)}"')
    lines.append('    assert len(set(s for _, s in DRAWINGS)) == 240, "duplicate sources in map"')
    lines.append('    for i in range(len(DRAWINGS) - 1):')
    lines.append('        assert DRAWINGS[i][0] < DRAWINGS[i + 1][0], f"frames out of order at {i}"')
    lines.append('    assert DRAWINGS[-1][0] == 479, f"last drawing must start at f479, got {DRAWINGS[-1][0]}"')
    lines.append('    total = 0')
    lines.append('    for i, (f, _) in enumerate(DRAWINGS):')
    lines.append('        nxt = DRAWINGS[i + 1][0] if i + 1 < len(DRAWINGS) else TOTAL_FRAMES + 1')
    lines.append('        total += nxt - f')
    lines.append('    assert total == TOTAL_FRAMES, f"durations sum {total}, expected {TOTAL_FRAMES}"')
    lines.append('    holds = [(f, DRAWINGS[i + 1][0] - f) for i, (f, _) in enumerate(DRAWINGS[:-1])')
    lines.append('             if DRAWINGS[i + 1][0] - f > 2]')
    lines.append('    assert holds == [], f"holds mismatch: {holds}"')
    lines.append('    return True\n')
    lines.append('if __name__ == "__main__":')
    lines.append('    validate()')
    lines.append('    print("framemap OK: 240 unique drawings, 480f, 0 holds, 12.00/sec")')
    with open(os.path.join(W, "framemap.py"), "w") as fh:
        fh.write("\n".join(lines))
    # write timesheet.csv
    with open(os.path.join(W, "timesheet.csv"), "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["drawing", "start_frame", "end_frame", "duration_f", "beat", "source"])
        for i, (f, src, b) in enumerate(drawings):
            nxt = drawings[i + 1][0] if i + 1 < len(drawings) else 481
            wr.writerow([i + 1, f, nxt - 1, nxt - f, b, src])
    # beat counts
    from collections import Counter
    print("beat counts:", dict(Counter(b for _, _, b in drawings)))
    print("framemap.py + timesheet.csv written: 240 drawings, last start 479")

if __name__ == "__main__":
    main()
