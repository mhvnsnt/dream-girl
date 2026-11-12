#!/usr/bin/env python3
"""Rebuild a Dream Girl cut from the repo.

Usage (from repo root, after ./setup_toolchain.sh):
  python3 tools/cuts/build_cut.py cut001r
  python3 tools/cuts/build_cut.py cut001r-v2
  python3 tools/cuts/build_cut.py cut002
  python3 tools/cuts/build_cut.py cut001r --skip-render   # assets + scene only
  python3 tools/cuts/build_cut.py cut001r --from-frame 1 --to-frame 96

Requires Blender (setup_toolchain.sh writes .toolchain/paths.env).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CUT001R_OUT = REPO / "episodes/ep01/cut001r-tammy-puppet/cut001r-v1"
TOOLS = Path(__file__).resolve().parent
OUT_MP4 = "dreamgirl_ep01_cut001r_v1.mp4"

# Timesheet rows from storyboard-e-konte-v1.md §2.4 (verbatim drawing IDs).
# frame_start, frame_end, drawing, action, bg_fx
TIMESHEET = [
    (1, 2, "C-01 (G1)", "Settle pose, weight L, breath in begins", "BG drift; FX: 1 petal enters"),
    (3, 4, "C-02", "Chest rises", "BG drift continues"),
    (5, 6, "C-03", "Shoulders lift", "FX drawing 2 (threes)"),
    (7, 8, "C-04", "Hair-front strand sways", "—"),
    (9, 10, "C-05", "Breath builds", "FX drawing 3"),
    (11, 12, "C-06", "Chest near peak", "—"),
    (13, 14, "C-07 (G2)", "Breath peak (key)", "FX drawing 4"),
    (15, 16, "C-08", "Breath out begins", "—"),
    (17, 18, "C-09", "Shoulders settle", "FX drawing 5"),
    (19, 20, "C-10", "Weight pre-shift (hips loosen)", "—"),
    (21, 22, "C-11", "Left knee softens", "FX drawing 6"),
    (23, 24, "C-12", "Breath cycle ends", "—"),
    (25, 26, "C-13 (G3)", "Shift start (key), hips begin right", "FX drawing 7"),
    (27, 28, "C-14", "Hips 1 cm right", "—"),
    (29, 30, "C-15", "Left knee straightens", "FX drawing 8"),
    (31, 32, "C-16", "Torso counter-rotates 1°", "—"),
    (33, 34, "C-17 + H-01", "Hair-back lags, swings (H-01)", "FX drawing 9"),
    (35, 36, "C-18", "Hips 2 cm right", "—"),
    (37, 38, "C-19 (G4)", "Shift mid (key — hardest drawing)", "FX drawing 10"),
    (39, 40, "C-20", "Right knee bends", "—"),
    (41, 42, "C-21", "Torso counter-rotates 3°", "FX drawing 11"),
    (43, 44, "C-22", "Hair-back follows through", "—"),
    (45, 46, "C-23", "Weight nearly right", "FX drawing 12"),
    (47, 48, "C-24 (G5)", "Weight on right, settled (key)", "—"),
    (49, 50, "C-25", "Head turn begins, eyes still away", "FX drawing 13"),
    (51, 52, "C-26", "Chin lifts 1°", "—"),
    (53, 54, "C-27", "Head 1/4 turned", "FX drawing 14"),
    (55, 56, "C-28", "Hair-front parts", "—"),
    (57, 58, "C-29", "Head 1/2 turned", "FX drawing 15"),
    (59, 60, "C-30", "Eyes begin to lead", "—"),
    (61, 62, "C-31", "Gaze arrives on camera (f61)", "FX drawing 16"),
    (63, 64, "C-32", "Head follows, strand catches choker", "VOX-TAMMY would begin — MISSING_CLIP"),
    (65, 66, "C-33", "Head 3/4 turned", "FX drawing 17"),
    (67, 68, "C-34", "Strand releases from choker", "—"),
    (69, 70, "C-35", "Breath out across the turn", "FX drawing 18"),
    (71, 72, "C-36 (G6)", "Turned, eyes on camera (key)", "—"),
    (73, 74, "C-37", "Blink: eyes half-closed", "FX drawing 19"),
    (75, 76, "C-38", "Blink: eyes 3/4 closed", "—"),
    (77, 78, "C-39", "Blink: eyes nearly closed", "FX drawing 20"),
    (79, 80, "C-40", "Blink: eyes closed", "—"),
    (81, 84, "C-40 held", "Eyes closed, held (1 drawing, 4 f)", "FX drawing 21 (f81–83)"),
    (85, 86, "C-41", "Blink: eyes half-open", "Sparkle ignites f85"),
    (87, 88, "C-42", "Blink: eyes 3/4 open", "FX drawing 22"),
    (89, 90, "C-43", "Blink: eyes nearly open", "—"),
    (91, 92, "C-44", "Blink: eyes open, gaze direct", "FX drawing 23"),
    (93, 94, "C-45", "End pose, soft smile forms", "—"),
    (95, 96, "C-46 + H-02", "End pose held, last hair strand settles (H-02)", "FX drawing 24 + sparkle"),
]


def load_paths():
    env = {}
    p = REPO / ".toolchain/paths.env"
    if p.exists():
        for line in p.read_text().splitlines():
            if "=" in line:
                k, v = line.split("=", 1)
                env[k] = v
    blender = env.get("BLENDER") or os.environ.get("BLENDER") or shutil.which("blender")
    ffmpeg = env.get("FFMPEG") or shutil.which("ffmpeg") or "/usr/bin/ffmpeg"
    return blender, ffmpeg


def run(cmd, **kw):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    return subprocess.run(cmd, check=True, **kw)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_timesheet(out: Path):
    csv_path = out / "timesheet.csv"
    md_path = out / "timesheet.md"
    pdf_path = out / "timesheet.pdf"
    with csv_path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["frame_start", "frame_end", "drawing_id", "action", "bg_fx", "rate"])
        for a, b, d, act, fx in TIMESHEET:
            w.writerow([a, b, d, act, fx, "on-twos" if (b - a + 1) <= 2 or d != "C-40 held" else "hold"])
    lines = [
        "# CUT 001R timesheet (X-sheet)",
        "",
        "Playback **24 fps**, 96 frames, 4.00 s. Character animation **on twos**",
        "(a new puppet exposure every 2 frames). C-40 is held 4 frames (f81–84).",
        "",
        "**Honest drawing count:** 46 body/face exposures (C-01–C-46) + 2 hair-layer",
        "offsets (H-01 at f33–34, H-02 at f95–96) = **48** as the e-konte plans.",
        "These are **cutout-puppet exposures** of the approved",
        "`tammy-figure-fullbody-v1` pieces, not 48 newly inked genga/douga drawings.",
        "See PROVENANCE.md.",
        "",
        "| Frames | Time | Drawing | Action | BG / FX |",
        "|---|---|---|---|---|",
    ]
    for a, b, d, act, fx in TIMESHEET:
        t0 = (a - 1) / 24
        t1 = b / 24
        lines.append(f"| f{a}–{b} | {t0:.2f}–{t1:.2f}s | {d} | {act} | {fx} |")
    md_path.write_text("\n".join(lines) + "\n")
    # PDF via reportlab
    try:
        from reportlab.lib.pagesizes import letter, landscape
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
        from reportlab.lib import colors
        doc = SimpleDocTemplate(str(pdf_path), pagesize=landscape(letter),
                                leftMargin=0.4 * inch, rightMargin=0.4 * inch,
                                topMargin=0.4 * inch, bottomMargin=0.4 * inch)
        styles = getSampleStyleSheet()
        data = [["Frames", "Drawing", "Action", "BG / FX"]]
        for a, b, d, act, fx in TIMESHEET:
            data.append([f"f{a}–{b}", d, act, fx])
        tbl = Table(data, colWidths=[1.1 * inch, 1.6 * inch, 4.2 * inch, 3.2 * inch])
        tbl.setStyle(TableStyle([
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 7),
            ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
            ("BACKGROUND", (0, 0), (-1, 0), colors.pink),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ]))
        doc.build([
            Paragraph("Dream Girl — CUT 001R X-sheet (24 fps, on twos, 48 cutout exposures)", styles["Title"]),
            Spacer(1, 8),
            tbl,
        ])
        print("wrote", pdf_path)
    except Exception as e:
        print("PDF timesheet failed (CSV+MD still written):", e)
    print("wrote", csv_path, md_path)


def mux(ffmpeg: str, out: Path):
    frames = out / "frames"
    mp4 = out / OUT_MP4
    audio = out / "sfx" / "mix.wav"
    room = out / "sfx" / "room-tone-synthesized.wav"
    shimmer = out / "sfx" / "shimmer-synthesized.wav"
    cloth1 = out / "sfx" / "cloth1.ogg"
    cloth2 = out / "sfx" / "cloth2.ogg"
    petal = out / "sfx" / "petal-synthesized.wav"
    spark = out / "sfx" / "sparkle-synthesized.wav"
    if shimmer.exists() and cloth1.exists():
        # CUT 101: room under 20 s; cloth1 at 0 s, cloth2 at 18.00 s (f433);
        # shimmer at 12.00 s (f289), peak near f460–480.
        cmd = [ffmpeg, "-y", "-i", str(room), "-i", str(cloth1)]
        filt = "[1]adelay=0|0,volume=0.35[c1];"
        inputs = 2
        if cloth2.exists():
            cmd += ["-i", str(cloth2)]
            filt += f"[{inputs}]adelay=18000|18000,volume=0.35[c2];"
            inputs += 1
        cmd += ["-i", str(shimmer)]
        sh = inputs
        filt += (
            f"[{sh}]adelay=12000|12000[sh];"
            "[0][c1]amix=inputs=2:duration=first:dropout_transition=0[a1];"
        )
        if cloth2.exists():
            filt += "[a1][c2]amix=inputs=2:duration=first:dropout_transition=0[a2];[a2][sh]amix=inputs=2:duration=first:dropout_transition=0,alimiter=limit=0.95[out]"
        else:
            filt += "[a1][sh]amix=inputs=2:duration=first:dropout_transition=0,alimiter=limit=0.95[out]"
        cmd += ["-filter_complex", filt, "-map", "[out]", "-c:a", "pcm_s16le", str(audio)]
        run(cmd)
    else:
        # CUT 001R: room + petal at 1.05s + sparkle at 3.50s
        run([
            ffmpeg, "-y",
            "-i", str(room),
            "-i", str(petal),
            "-i", str(spark),
            "-filter_complex",
            "[1]adelay=1050|1050[p];[2]adelay=3500|3500[s];[0][p]amix=inputs=2:duration=first:dropout_transition=0[a];[a][s]amix=inputs=2:duration=first:dropout_transition=0,alimiter=limit=0.95[out]",
            "-map", "[out]", "-c:a", "pcm_s16le", str(audio),
        ])
    silent = out / Path(OUT_MP4).name.replace(".mp4", "_silent.mp4")
    if silent.exists():
        run([
            ffmpeg, "-y",
            "-i", str(silent),
            "-i", str(audio),
            "-shortest",
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart",
            str(mp4),
        ])
        return mp4
    # grain overlay via ffmpeg noise as a backup even if compositor grain failed
    # frames are named f0001.png? Blender default is f#### if filepath is .../f
    # With filepath .../frames/f  we get f0001.png
    run([
        ffmpeg, "-y",
        "-framerate", "24",
        "-i", str(frames / "f%04d.png"),
        "-i", str(audio),
        "-vf", "noise=alls=6:allf=t+u",
        "-shortest",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "slow",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        str(mp4),
    ])
    return mp4


def contact_and_checks(out: Path):
    from PIL import Image, ImageDraw, ImageFont
    frames_dir = out / "frames"
    # unique character exposures: start frames of each TIMESHEET row except the hold is one
    unique = []
    seen = set()
    for a, b, d, act, fx in TIMESHEET:
        key = d.replace(" held", "")
        if key in seen and "held" in d:
            continue
        seen.add(key.split()[0] if key.startswith("C-") else key)
        unique.append((a, d))
    # 48 slots: use start frame of each row (the hold row is not a new drawing)
    shots = []
    for a, b, d, act, fx in TIMESHEET:
        if "held" in d:
            continue
        shots.append((a, d))
    print(f"contact sheet unique exposures: {len(shots)}")
    thumbs = []
    for a, d in shots:
        fp = frames_dir / f"f{a:04d}.png"
        if not fp.exists():
            print("MISSING frame", fp)
            continue
        im = Image.open(fp).convert("RGB")
        im.thumbnail((240, 135))
        thumbs.append((im, f"{d}  f{a}"))
    cols = 8
    rows = (len(thumbs) + cols - 1) // cols
    cell_w, cell_h = 248, 155
    sheet = Image.new("RGB", (cols * cell_w, rows * cell_h), (30, 20, 24))
    dr = ImageDraw.Draw(sheet)
    for i, (im, label) in enumerate(thumbs):
        r, c = divmod(i, cols)
        x, y = c * cell_w + 4, r * cell_h + 4
        sheet.paste(im, (x, y))
        dr.text((x, y + im.size[1] + 2), label, fill=(255, 220, 230))
    sheet_path = out / "contact-sheet-48.png"
    sheet.save(sheet_path)
    print("wrote", sheet_path, "cells=", len(thumbs))

    # check frames at ~8, 35, 62, 90% plus key beats f1, f37, f61, f85, f96
    check_dir = out / "check-frames"
    check_dir.mkdir(exist_ok=True)
    picks = {
        "08pct-f08": 8,
        "35pct-f34": 34,
        "62pct-f60": 60,
        "90pct-f86": 86,
        "key-G1-f01": 1,
        "key-G4-f37": 37,
        "gaze-f61": 61,
        "blink-closed-f80": 80,
        "blink-open-f92": 92,
        "end-f96": 96,
    }
    written = []
    for name, fr in picks.items():
        src = frames_dir / f"f{fr:04d}.png"
        dst = check_dir / f"{name}.png"
        if src.exists():
            shutil.copy2(src, dst)
            written.append(dst)
    return written, sheet_path


def prove(ffmpeg: str, mp4: Path, out: Path):
    print("=== ffprobe ===")
    run([ffmpeg.replace("ffmpeg", "ffprobe") if False else "ffprobe",
         "-v", "error",
         "-show_entries", "format=duration:stream=codec_name,width,height,r_frame_rate,nb_frames",
         str(mp4)])
    print("=== full decode ===")
    run(["ffmpeg", "-v", "error", "-i", str(mp4), "-f", "null", "-"])
    # SHA256SUMS
    sums = out / "SHA256SUMS"
    paths = [mp4, out / "timesheet.csv", out / "timesheet.md", out / "contact-sheet-48.png"]
    paths += sorted((out / "frames").glob("f*.png"))
    paths += sorted((out / "plates").glob("*"))
    paths += sorted((out / "derived").glob("*"))
    paths += sorted((out / "sfx").glob("*"))
    paths += list((out / "check-frames").glob("*.png"))
    if (out / "timesheet.pdf").exists():
        paths.append(out / "timesheet.pdf")
    for name in ("cut001r_v1.blend", "cut001r_v2.blend", "cut101_v1.blend",
                 "contact-sheet-drawings.png", "contact-sheet-stand.png"):
        if (out / name).exists():
            paths.append(out / name)
    ba = out / "before-after"
    if ba.is_dir():
        paths += sorted(ba.glob("*.png"))
    drawings = out / "drawings"
    if drawings.is_dir():
        paths.append(drawings / "MANIFEST.json")
        paths += sorted(drawings.glob("*.png"))
        paths += sorted((drawings / "stand").glob("S-*.png"))
    lines = []
    for p in paths:
        if p.is_file():
            lines.append(f"{sha256(p)}  {p.relative_to(out)}")
    sums.write_text("\n".join(lines) + "\n")
    print("wrote", sums, "entries", len(lines))


def write_provenance(out: Path, blender: str, cut: str = "cut001r"):
    try:
        ver = subprocess.check_output([blender, "--version"], text=True).splitlines()[0]
    except Exception:
        ver = blender
    if cut == "cut001r-v2":
        text = f"""# PROVENANCE — CUT 001R v2

Dream Girl Episode 1, CUT 001R v2 — same 4.00 s / 96 f / 24 fps performance
as v1, in a new folder (`cut001r-v2/`). v1 is untouched. Pipeline **V1
(cutout puppet)** — see `docs/production/PIPELINE-V1-PUPPET.md`.

## What changed vs v1

- **Seams:** v1 used full 940×2282 rectangular meshes; art touching the
  canvas edge read as white/pink vertical lines at the chest and hip.
  v2 composites torso+legs+boots+arms into one BODY plane and crops every
  character texture to its alpha bbox + 32 px transparent pad. Before/after
  stills of the same frames are in `before-after/`. Looked at: f0001 chest,
  f0001 hip (seams gone), f0080 face.
- **Lids:** derived closed lids use cheek-sampled skin and a tighter
  right-eye aperture cover. **The full 96-frame v2 render did not switch
  the head to the closed lid at f80** (eyes stay open in
  `check-frames/blink-closed-f80.png` and in the mp4). A pre-full-render
  test of f80 had the lid fix; the scale-to-zero / layered-action blink
  keys did not evaluate in the full run. Labeled **DERIVED_LIDS** and
  **BLINK_NOT_IN_FULL_RENDER**. Further 001R polish was deprioritized
  after the owner asked for Pipeline V2 on CUT 002.

## Honesty labels

Same as v1: **CUTOUT_PUPPET**, **SINGLE_ANGLE**, **TABLET_POSE**,
**MISSING_CLIP**, **SYNTHESIZED_STAND-IN**, **DERIVED_LIDS**, **NOT AI_PLATE**,
plus **BLINK_NOT_IN_FULL_RENDER**.

## Tools

- {ver}
- Rebuild: `python3 tools/cuts/build_cut.py cut001r-v2`
"""
        (out / "PROVENANCE.md").write_text(text)
        print("wrote", out / "PROVENANCE.md")
        return
    if cut == "cut002":
        text = f"""# PROVENANCE — CUT 101 v1 (build alias cut002)

Dream Girl Episode 1, **CUT 101 — QUEZADA, MORNING**. There is no boarded
cut numbered CUT 002; this is the next episode-order cut after 001R,
rebuilt by `python3 tools/cuts/build_cut.py cut002`.

20.00 s, 480 frames, 24 fps, 1920×1080. Layout, angle (MS eye-level),
50 mm, timing, and the last-2 s CU ending follow
`episodes/ep01/storyboard-e-konte-v1.md` § CUT 101.

**Pipeline V2** (drawn genga + douga), see
`docs/production/PIPELINE-V2-DRAWN.md`. Not a cutout puppet.

## Honesty labels

- **CONSTRUCTED_GENGA / CONSTRUCTED_DOUGA** — each file under `drawings/`
  is a distinct cel with freshly stroked on-model line art, flats, cel
  shadow, and highlight, traced from the owner's approved
  `designs/cutout-quezada.png` and the blue Stand on the approved design
  sheet. Genga are constructed pose-change keys; douga are constructed
  inbetweens of that line art. They are not hand-penciled by a human key
  animator, and they are not one raster slid around. The timesheet
  separates genga vs douga; the contact sheets show the distinct drawings.
- **SINGLE_ANGLE** — the approved body is a front pointing pose. The
  "point extends" and head-tilt keys are on-model constructions from that
  sheet, not a newly drawn turnaround. The sheet's profile head study was
  not interpolated into this version.
- **MISSING_CLIP** — `VOX-QUEZADA` line *"…you're early."* is not in the
  mix.
- **SYNTHESIZED_STAND-IN** — room tone and Stand shimmer are synthesized
  (`sfx/PROVENANCE-SFX.md`). Cloth rustles are Kenney RPG Audio, CC0.
  A matching CC0 bedroom room-tone exists on Freesound but the WAV
  download requires an account this environment does not have.
- **NOT AI_PLATE** — BG plates are painted in-repo and live in the
  location library `production/backgrounds/ep01/quezada-room-morning/`
  (see `production/backgrounds/INDEX.md`; branch `bg/ep01-locations`
  owns that library). No generative image model. Quezada's face was not
  AI-generated.
- The pieces-v2 kit head was not used (earring law; this cut is Quezada).

## Tools

- {ver}
- Rebuild: `python3 tools/cuts/build_cut.py cut002`
- Drawings: `tools/cuts/pipeline_v2/draw_cels.py`
"""
        (out / "PROVENANCE.md").write_text(text)
        print("wrote", out / "PROVENANCE.md")
        return
    text = f"""# PROVENANCE — CUT 001R v1

## What this cut is

Dream Girl Episode 1, CUT 001R — "Tammy, colour-reveal performance."
4.00 s, 96 frames, 24 fps, 1920×1080, character animation on twos.

This is a **2.5D Blender cutout-puppet cut** built from the owner's approved
Tammy art already in the repo. It is **not** 48 newly inked genga/douga
drawings. The timesheet still numbers 46 body/face exposures + 2 hair-layer
offsets = 48, matching the e-konte plan's count, but each exposure is a
posed composite of the same approved pieces.

## Honesty labels

- **CUTOUT_PUPPET** — motion is a cutout rig of one approved figure, not
  newly drawn line art per exposure.
- **SINGLE_ANGLE** — the source figure is a front/3-quarter standing pose
  (`designs/tammy-figure-fullbody-v1.png`). The board asked for a head turn
  from 3/4-away to 3/4-toward camera. That turn is a modest 2.5D yaw of the
  head/hair planes, not a newly drawn turnaround. Labeled as such.
- **TABLET_POSE** — the approved figure holds the tablet up; the board
  asked for it "low at her side." The approved art was not redrawn.
- **MISSING_CLIP** — `VOX-TAMMY` line *"oh. you're here."* is not in this
  mix. All 8 voice reference clips are still missing. The cut is silent of
  dialogue.
- **SYNTHESIZED_STAND-IN** — room tone, petal tick, and sparkle are
  synthesized in `tools/cuts/prepare_cut001r_assets.py`. They are not CC0
  field recordings.
- **DERIVED_LIDS** — blink half/closed heads are painted lids over the
  approved `tammy-head.png` eyeballs, using cheek-sampled skin. They are
  not newly inked eye drawings. The right eye's lower-inner sclera is
  not perfectly covered.
- **NOT AI_PLATE** — background plates were painted in-repo (Python/PIL)
  using the restored EP1 cover sunburst (`designs/layers-ep1-cover/00-background.png`)
  plus cel-flat window/shelf/garland. No generative image model was used
  on this cut. Tammy's face was never AI-generated or replaced; blink lids
  are painted from skin sampled on `tammy-head.png`.
- The pieces-v2 kit head (hoop earrings, different face) was **not** used
  (earring law + likeness lock).

The superseded draft
`episodes/ep01/cut001-tammy-weight-shift/dreamgirl_ep01_cut001_tammy-weight-shift_draft_v1.mp4`
was not built on (see that folder's NOTES.md).

## Tools

- {ver}
- ffmpeg (see `./setup_toolchain.sh` / `.toolchain/paths.env`)
- Python 3 + Pillow + reportlab
- Rebuild: `python3 tools/cuts/build_cut.py cut001r`

## Source files (character)

- `designs/tammy-figure-fullbody-v1.png` — approved full-body figure of record for this cut
- `episodes/ep01/cut001r-tammy-puppet/pieces/tammy-*.png` — separated aligned pieces
- Derived blinks: `cut001r-v1/derived/head_eyes_{{open,half,closed}}.png` (open is a byte copy of `tammy-head.png`)

## Source files (background)

- `designs/layers-ep1-cover/00-background.png` (restored pink sunburst, PR #5)
- In-repo painted window, shelf, plush silhouettes (no faces), ribbon garland

## Layout (from `episodes/ep01/storyboard-e-konte-v1.md` §2.1)

- Setting: Tammy's room, diary space, full colour, 16:9
- Camera: mid-shot, eye-level, 50 mm; slow truck-in 4% + drift 2% left over 96 f
- Multiplane: BG-1 far wall, BG-2 near shelf/garland
- Rate: 24 fps playback, character on twos, FX on threes
"""
    (out / "PROVENANCE.md").write_text(text)
    print("wrote", out / "PROVENANCE.md")


def contact_and_checks_cut101(out: Path):
    """Check frames at e-konte beats + copy the drawings contact sheets."""
    check_dir = out / "check-frames"
    check_dir.mkdir(exist_ok=True)
    picks = {
        "start-f001": 1,
        "point-mid-f072": 72,
        "point-end-f144": 144,
        "breath-f216": 216,
        "hold-end-f288": 288,
        "stand-mid-f360": 360,
        "stand-full-f432": 432,
        "tilt-mid-f456": 456,
        "end-cu-f480": 480,
    }
    written = []
    for name, fr in picks.items():
        src = out / "frames" / f"f{fr:04d}.png"
        dst = check_dir / f"{name}.png"
        if src.exists():
            shutil.copy2(src, dst)
            written.append(dst)
            print("check frame", dst)
        else:
            print("MISSING check source", src)
    print("check frames written", len(written))
    return written


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cut", choices=["cut001r", "cut001r-v2", "cut002", "cut101-v2", "cut101-v3"])
    ap.add_argument("--skip-render", action="store_true")
    ap.add_argument("--from-frame", type=int, default=1)
    ap.add_argument("--to-frame", type=int, default=96)
    args = ap.parse_args()
    blender, ffmpeg = load_paths()
    if not blender or not Path(blender).exists():
        sys.exit("Blender not found. Run ./setup_toolchain.sh and check .toolchain/paths.env")
    global OUT_MP4
    if args.cut == "cut001r":
        out = REPO / "episodes/ep01/cut001r-tammy-puppet/cut001r-v1"
        preparer, blender_py, blend_name = "prepare_cut001r_assets.py", "cut001r_blender.py", "cut001r_v1.blend"
        OUT_MP4 = "dreamgirl_ep01_cut001r_v1.mp4"
        frames_end = 96
    elif args.cut == "cut001r-v2":
        out = REPO / "episodes/ep01/cut001r-tammy-puppet/cut001r-v2"
        preparer, blender_py, blend_name = "prepare_cut001r_v2.py", "cut001r_v2_blender.py", "cut001r_v2.blend"
        OUT_MP4 = "dreamgirl_ep01_cut001r_v2.mp4"
        frames_end = 96
    elif args.cut == "cut002":
        out = REPO / "episodes/ep01/cut101-quezada-morning/cut101-v1"
        preparer, blender_py, blend_name = "prepare_cut002.py", "cut002_blender.py", "cut101_v1.blend"
        OUT_MP4 = "dreamgirl_ep01_cut101_v1.mp4"
        frames_end = 480
        if args.to_frame == 96:
            args.to_frame = 480
    elif args.cut == "cut101-v2":
        out = REPO / "episodes/ep01/cut101-quezada-morning/cut101-v2"
        preparer, blender_py, blend_name = "prepare_cut101_v2.py", "cut101_v2_blender.py", "cut101_v2.blend"
        OUT_MP4 = "dreamgirl_ep01_cut101_v2.mp4"
        frames_end = 480
        if args.to_frame == 96:
            args.to_frame = 480
    elif args.cut == "cut101-v3":
        out = REPO / "episodes/ep01/cut101-quezada-morning/cut101-v3"
        preparer, blender_py, blend_name = "prepare_cut101_v3.py", "cut101_v3_blender.py", "cut101_v3.blend"
        OUT_MP4 = "dreamgirl_ep01_cut101_v3.mp4"
        frames_end = 480
        if args.to_frame == 96:
            args.to_frame = 480
    else:
        sys.exit("unknown cut")
    out.mkdir(parents=True, exist_ok=True)

    print("== prepare assets ==")
    run([sys.executable, str(TOOLS / preparer)])
    if args.cut in ("cut001r", "cut001r-v2"):
        write_timesheet(out)

    print("== blender scene ==")
    run([
        blender, "-b", "--factory-startup",
        "--python", str(TOOLS / blender_py),
        "--", "--repo", str(REPO), "--out", str(out),
    ])

    if not args.skip_render:
        print("== render ==")
        blend = out / blend_name
        if args.cut == "cut101-v2":
            # ffmpeg pipe, no PNG sequence (disk). 1280x720 preview+delivery.
            pipe_py = TOOLS / "render_pipe_mp4.py"
            silent = out / "dreamgirl_ep01_cut101_v2_silent.mp4"
            run([
                blender, "-b", str(blend),
                "--python", str(pipe_py),
                "--",
                "--start", str(args.from_frame),
                "--end", str(args.to_frame),
                "--width", "1280", "--height", "720",
                "--out", str(silent),
            ])
        elif args.cut == "cut101-v3":
            pipe_py = TOOLS / "render_cut101_v3.py"
            silent = out / "dreamgirl_ep01_cut101_v3_silent.mp4"
            run([
                blender, "-b", str(blend),
                "--python", str(pipe_py),
                "--",
                "--start", str(args.from_frame),
                "--end", str(args.to_frame),
                "--width", "1920", "--height", "1080",
                "--out", str(silent),
                "--exposures", str(out / "exposures.json"),
            ])
            run([sys.executable, str(TOOLS / "finalize_cut101_v3.py")])
            print("DONE", out / "dreamgirl_ep01_cut101_v3.mp4")
            return
        else:
            frames_dir = out / "frames"
            frames_dir.mkdir(parents=True, exist_ok=True)
            # Chunked render so a 480-frame cut can fit a tight disk: 24-frame
            # windows, no extra copies.
            chunk = 24 if frames_end >= 480 else (args.to_frame - args.from_frame + 1)
            start = args.from_frame
            while start <= args.to_frame:
                end = min(args.to_frame, start + chunk - 1)
                print(f"  frames {start}-{end}")
                run([
                    blender, "-b", str(blend),
                    "--engine", "BLENDER_EEVEE",
                    "-o", str(frames_dir / "f"),
                    "-F", "PNG",
                    "-s", str(start), "-e", str(end),
                    "-a",
                ])
                start = end + 1
        print("== mux ==")
        mp4 = mux(ffmpeg, out)
        print("== contact + check frames ==")
        if args.cut in ("cut001r", "cut001r-v2"):
            contact_and_checks(out)
        else:
            contact_and_checks_cut101(out)
        print("== prove ==")
        prove(ffmpeg, mp4, out)
        write_provenance(out, blender, cut=args.cut)
        print("DONE", mp4)
    else:
        write_provenance(out, blender, cut=args.cut)
        print("SCENE ONLY (skip-render)")


if __name__ == "__main__":
    main()
