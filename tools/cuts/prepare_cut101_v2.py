#!/usr/bin/env python3
"""Prepare CUT 101 v2 assets (keep v1). Rebuild: tools/cuts/build_cut.py cut101-v2."""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))

from tools.cuts.pipeline_v2.quezada_v2 import build_cut101_v2_drawings, cut101_v2_timeline
from tools.cuts.pipeline_v2.paint_room_v2 import write_plates

OUT = REPO / "episodes/ep01/cut101-quezada-morning/cut101-v2"
BG_LIB = REPO / "production/backgrounds/ep01/quezada-room-morning"
V1_SFX = REPO / "episodes/ep01/cut101-quezada-morning/cut101-v1/sfx"


def link_plates():
    BG_LIB.mkdir(parents=True, exist_ok=True)
    write_plates(BG_LIB)
    plates = OUT / "plates"
    plates.mkdir(parents=True, exist_ok=True)
    for name in ("bg-room-v2.png", "mid-shaft-v2.png", "mid-shadow-v2.png", "fg-bed-v2.png"):
        src = BG_LIB / name
        dst = plates / name
        if dst.exists() or dst.is_symlink():
            dst.unlink()
        # relative link from cut plates/ into the library
        rel = Path("../../../../../production/backgrounds/ep01/quezada-room-morning") / name
        dst.symlink_to(rel)
        if not src.exists():
            raise FileNotFoundError(src)
    print("plates linked into", plates)


def copy_sfx():
    dest = OUT / "sfx"
    dest.mkdir(parents=True, exist_ok=True)
    if not V1_SFX.exists():
        print("WARN: v1 sfx missing, skipping copy")
        return
    for p in V1_SFX.iterdir():
        if p.is_file():
            shutil.copy2(p, dest / p.name)
    print("sfx copied")


def write_timesheet(counts: dict):
    exp, unique = cut101_v2_timeline()
    # CSV of every exposure
    csv = OUT / "timesheet.csv"
    lines = ["frame,drawing,kind,group,rate"]
    for f, name, kind in exp:
        group = unique[name][1]
        rate = "on-threes" if group == "stand" else "on-twos"
        # one row per unique (frame, drawing) — exp has both Q and S on same frames later
        lines.append(f"{f},{name},{kind},{group},{rate}")
    csv.write_text("\n".join(lines) + "\n")

    qg, qd = counts["quezada_genga"], counts["quezada_douga"]
    sg, sd = counts["stand_genga"], counts["stand_douga"]
    total = counts["unique_total"]
    md = OUT / "timesheet.md"
    md.write_text(f"""# CUT 101 v2 timesheet (X-sheet) — Pipeline V2

Playback **24 fps**, 480 frames, 20.00 s. Layout, angle, lens and timing from
`episodes/ep01/storyboard-e-konte-v1.md` § CUT 101 — QUEZADA, MORNING.

This is a new version folder (`cut101-v2`). v1 is kept.

## Honest drawing count (genga vs douga)

- Quezada genga: **{qg}** (point start / mid / extend; breath rest / peak; notice start / end).
- Quezada douga: **{qd}** (point inbetweens on twos with spacing/arcs; 6 breath inbetweens reused as a cycle; notice inbetweens).
  Breath drawings after the first cycle are **reused**, not new drawings.
- Stand genga: **{sg}** (S-01, S-16, S-32, S-48).
- Stand douga: **{sd}** (forming inbetweens on threes).
- **Total unique drawings: {total}**.

Cels are the owner's restored design-sheet ink, posed as distinct drawings
(weight shift, head turn/tilt, point extend, breath, notice). They are
**not** a posterized threshold of a photo, and not one image slid around.
See PROVENANCE.md. Contact sheets: `contact-sheet-keys.png` (genga),
`contact-sheet-drawings.png` (all Quezada unique), `contact-sheet-stand.png`.

Line [PH] '...you're early.' (VOX-QUEZADA, f433-480) is MISSING_CLIP.

| Frames | Time | Drawing | Kind | Action | Rate |
|---|---|---|---|---|---|
| f1–2 | 0.00–0.08s | Q-01 | genga | Settle: arm lower, weight back, head not yet on the mirror | on-twos |
| f71–72 | 2.92–3.00s | Q-36 | genga | Point mid-extend, weight shifting, head turning to the glass | on-twos |
| f143–144 | 5.92–6.00s | Q-72 | genga | Signature point fully extended, checking it in the mirror | on-twos |
| f145–288 | 6.00–12.00s | B-1…B-8 | genga+douga | Hold, breath cycle only (8 unique, reused) | on-twos |
| f289–432 | 12.00–18.00s | S-01…S-48 | genga+douga | Blue Stand forms in the mirror (48 unique, on threes) | on-threes |
| f433–434 | 18.00–18.08s | N-01 | genga | Notices the Stand — still in the point | on-twos |
| f479–480 | 19.92–20.00s | N-24 | genga | Head tilt, lean in; CU on overlapping hands | on-twos |
""")
    print("timesheet written", csv, md)


def write_notes_and_provenance(counts: dict):
    (OUT / "NOTES.md").write_text(f"""# CUT 101 v2 notes (keep v1)

Pipeline V2 — {counts['unique_total']} unique drawings
({counts['quezada_genga']} Quezada genga + {counts['quezada_douga']} Quezada douga +
{counts['stand_genga']} Stand genga + {counts['stand_douga']} Stand douga).

v1 read as a posterized photo trace, with near-identical drawings (arm only),
a flat box BG, and a magenta missing-texture Stand. This version:

- Uses the owner's restored design-sheet ink (`designs/cutout-quezada.png` +
  the Quezada sheet) as clean line art. No threshold/posterize pass.
- Distinct keys: point start / mid / extend, weight shift, head turn, breath,
  notice head-tilt. Inbetweens on twos (Stand on threes) with eased arcs.
- Cel shadow (cool, window-far) and a warm window rim.
- BG plates upgraded in `production/backgrounds/ep01/quezada-room-morning/`
  as `*-v2.png` (library can adopt; v1 plates left in place).
- Stand is the sheet's blue guardian, sequence `drawings/stand/hold/f0001.png`
  for all 480 frames (transparent until f289) so the texture path cannot go magenta.

See check-frames/ and contact-sheet-keys.png before judging.
""")
    (OUT / "PROVENANCE.md").write_text("""# PROVENANCE — CUT 101 v2

- Character cels: **CONSTRUCTED_GENGA / CONSTRUCTED_DOUGA** from the owner's
  restored Quezada design sheet and approved cutout (clean anime ink already
  in the sheet). Not AI-generated faces. Not a threshold of a photograph.
  Likeness anchors checked against `docs/BIBLE.md` (dreads-over-eyes, septum,
  branch mark, full neck tattoo with throat eye, lettered hands, graphic tee,
  strapped pants, platform boots).
- Stand: extracted from the same design sheet (blue spectral guardian).
  Forming inbetweens are constructed (opacity, scale, energy strokes).
- Background: **NOT AI_PLATE**. Painted in-repo by
  `tools/cuts/pipeline_v2/paint_room_v2.py`. Deposited as
  `production/backgrounds/ep01/quezada-room-morning/*-v2.png`.
- SFX: same as v1 — Kenney CC0 cloth rustle; synthesized room tone and
  shimmer (SYNTHESIZED_STAND-IN). `VOX-QUEZADA` is MISSING_CLIP.
  See `sfx/PROVENANCE-SFX.md`.
- Tools: Blender 5.2.0 LTS EEVEE, Python/PIL/numpy, ffmpeg pipe to H.264.
- Rebuild: `python3 tools/cuts/build_cut.py cut101-v2`
""")
    print("NOTES + PROVENANCE written")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    link_plates()
    copy_sfx()
    print("== drawings ==")
    counts = build_cut101_v2_drawings(OUT)
    print("counts", {k: counts[k] for k in counts if k != "unique" and k != "exposures"})
    write_timesheet(counts)
    write_notes_and_provenance(counts)
    print("PREPARE DONE", OUT)


if __name__ == "__main__":
    main()
