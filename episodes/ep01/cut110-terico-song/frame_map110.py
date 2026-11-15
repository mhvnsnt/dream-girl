#!/usr/bin/env python3
"""CUT 110 ROUND 1 — regenerate FRAME-MAP.md from timesheet.csv.
Ranges group consecutive frames showing the same drawing (twos: 2f each).
Run after assemble110.py. ROUND 1: 264 unique, 12.00/sec, 0 holds."""
import csv

BASE = __file__.rsplit("/", 1)[0]
rows = []
with open(f"{BASE}/timesheet.csv") as f:
    for r in csv.DictReader(f):
        rows.append((int(r["frame"]), r["drawing"], r["beat"]))

ranges = []
start, prev = rows[0][0], rows[0]
for fr, dr, bt in rows[1:]:
    if dr != prev[1]:
        ranges.append((start, prev[0], prev[1], prev[2]))
        start = fr
    prev = (fr, dr, bt)
ranges.append((start, prev[0], prev[1], prev[2]))

lines = []
lines.append("# FRAME-MAP — CUT 110 TERICO, THE SONG (dream girl EP01)")
lines.append("")
lines.append("22.0s | 528f @ 24fps | twos | 264 exposures | 264 unique drawings |")
lines.append("12.00 unique/sec | 0 holds. ROUND 1 (quality-loop run 109 gaps): A10")
lines.append("re-generated as a10-r3 (warm brown skin, full color); Beat B turn")
lines.append("completed to upright with b7-r3 c05 (345deg) + c04 (0deg); K2 and b1c07")
lines.append("holds removed. Generated from timesheet.csv (assemble110.py MAP is")
lines.append("the single source of truth; this map is its print).")
lines.append("")
lines.append("## Beat A — INTRO (f001–f240, MS eye-level, warm host mouth shapes)")
lines.append("K1 + 119 cells, grid order a1–a10-r3 (a2 c01 skipped — angry face,")
lines.append("UNUSED). a10-r3 replaces the v1 a10 B&W wash: warm brown skin held,")
lines.append("full color, quiet landing mouths. A10-r3 framing is slightly tighter")
lines.append("than a1–a9 (vinyl half-cut at the bottom edge, label not visible) —")
lines.append("disclosed; the label CU is Beat B's job.")
lines.append("Line (konte, [ASSUMED] wording): \"this one's for the girl nobody")
lines.append("knows — and everybody knows.\" VOX-TERICO: MISSING_CLIP (no voice ref).")
lines.append("")
lines.append("## Beat B — LABEL CU (f241–f384, cutaway insert, vinyl label turns)")
lines.append("K2 (2f) + 71 cells ANGLE-ORDERED, not row-major:")
lines.append("U (0deg, 22 cells) -> R45 (13) -> R90 (5) -> X (upside-down, 22)")
lines.append("-> L135 (4) -> L90 (1) -> L45 (2) -> 345deg (1, b7-r3 c05)")
lines.append("-> 0deg upright (1, b7-r3 c04). The label turns 0deg -> 360deg clockwise")
lines.append("in 9 visible steps over 6s — STEPPED, not a smooth spin: the generated")
lines.append("angle pool clusters at upright/upside-down and has no 135deg")
lines.append("intermediates, so a smooth 360deg turn would jump; the stepped turn is")
lines.append("the honest reading of the material. The turn now ENDS UPRIGHT; Beat C")
lines.append("cuts back to MS. All Beat B cells render FULL-BLEED 16:9 center-crop")
lines.append("to match K2 — the v1 f245 key->cell reframing step is gone (f243 lum")
lines.append("jump 14.62%, f245 0.97%). A/C MS cells stay fit-in-1080 (a 16:9 crop")
lines.append("decapitates Terico — eye-tested); the framing split between MS")
lines.append("(pillarbox) and CU (full-bleed) remains, disclosed.")
lines.append("")
lines.append("## Beat C — SMILE (f385–f528, MS, vinyl up, smile builds then eases)")
lines.append("K3 + 71 cells: c1 (soft hold) -> c2 (grin builds) -> c4 (broad-grin peak)")
lines.append("-> c5 (eases) -> c3 (soft hold) -> c6 (softest end). c1c01 is the spare.")
lines.append("Audience murmur (synthesized walla) f385–528.")
lines.append("")
lines.append("## Slot map (drawing ranges)")
lines.append("")
lines.append("| frames | drawing | beat |")
lines.append("|---|---|---|")
for s, e, dr, bt in ranges:
    lines.append(f"| f{s:03d}–f{e:03d} | {dr} | {bt} |")
lines.append("")
open(f"{BASE}/FRAME-MAP.md", "w").write("\n".join(lines) + "\n")
print(f"FRAME-MAP.md written: {len(ranges)} ranges")
