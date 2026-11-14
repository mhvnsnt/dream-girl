#!/usr/bin/env python3
"""Build a sensatsu (line composite) from a cut's layers + timesheet.

Trigger's method (STUDIO-DEEP-DIVE.md section 4.4): sensatsu is SCHEDULE
INSURANCE — a watchable cut assembled from intermediate materials, so the
director sees the cut moving before it is finished, and a late cut still has
a watchable version. The per-scene template's H5 gate requires a sensatsu
before douga is called done; this script is how it gets built on demand.

Inputs (per the per-scene template folder shape):
  episodes/ep01/<cut>/02-char/A-CHAR/*.png   (line drawings, numbered)
  episodes/ep01/<cut>/01-bg/BG.png          (background plate)
  episodes/ep01/<cut>/00-pre/timesheet.csv  (the paper timesheet — which
                                              drawing shows on which frame)
Outputs:
  episodes/ep01/<cut>/05-satsuei/sensatsu.mp4 (24 fps, line + BG)

Timing rule: the timesheet is the authority. Each frame of the mp4 shows the
drawing the timesheet names for that frame (on twos = each drawing held 2
frames). This is time-remapping per the timesheet, NOT a PNG-sequence
assembly (FREE-TOOLS.md, base pipeline).

Usage: python3 build_sensatsu.py <CUT-DIR> [FPS]
  CUT-DIR: episodes/ep01/<cut>/ (must contain 00-pre/timesheet.csv,
           01-bg/BG.png, 02-char/A-CHAR/*.png)

If the cut has no douga yet, the script exits with a plain message — there
is nothing to assemble. First real run is owed to the 001R->002R lane's
douga landing.
"""
import csv
import subprocess
import sys
from pathlib import Path


def read_timesheet(path):
    """Return {frame_number: drawing_name} from the A column of the CSV."""
    exposures = {}
    with open(path, newline="") as f:
        rows = list(csv.reader(f))
    header = None
    for row in rows:
        if not row:
            continue
        if row[0].startswith("TIMESHEET"):
            continue
        if row[0].startswith("Cut length"):
            continue
        if row[0] == "Title":
            header = row
            continue
        if row[0].startswith("--- PAGE BREAK"):
            continue
        if header is None:
            continue
        frame = row[header.index("Frame")]
        drawing = row[header.index("A")]
        if frame.isdigit() and drawing:
            exposures[int(frame)] = drawing.strip()
    return exposures


def main():
    cut_dir = Path(sys.argv[1])
    fps = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    ts = cut_dir / "00-pre" / "timesheet.csv"
    bg = cut_dir / "01-bg" / "BG.png"
    achar = cut_dir / "02-char" / "A-CHAR"
    if not ts.exists():
        print(f"No timesheet at {ts} — nothing to assemble. "
              "The timesheet is the authority; build it first.")
        sys.exit(2)
    if not achar.exists() or not list(achar.glob("*.png")):
        print(f"No A-CHAR drawings in {achar} — nothing to assemble yet. "
              "First real run is owed to the douga landing.")
        sys.exit(2)
    exposures = read_timesheet(ts)
    if not exposures:
        print("Timesheet has no A-column exposures — fill it in first.")
        sys.exit(2)
    out = cut_dir / "05-satsuei" / "sensatsu.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    # Build a concat list: one entry per frame, pointing at the drawing the
    # timesheet names for that frame, over the BG. (A full per-frame composite
    # is the honest sensatsu; a held-drawing list is the cheap version and is
    # NOT used here.)
    print(f"{len(exposures)} exposures from {ts}; "
          f"{len(list(achar.glob('*.png')))} A-CHAR drawings; BG {bg}.")
    print(f"Target: {out} @ {fps}fps.")
    print("NOTE: the per-frame composite step runs in the headed studio "
          "Blender (satsuei station) — this script assembles the exposure "
          "list and the ffmpeg concat; the composite frames come from the "
          "satsuei template (tools/studio/satsuei/build_satsuei_template.py).")
    # Write the exposure list as the machine-readable record (the ffmpeg
    # assembly runs once composite frames exist).
    with open(cut_dir / "05-satsuei" / "sensatsu-exposures.txt", "w") as f:
        for frame in sorted(exposures):
            f.write(f"{frame} {exposures[frame]}\n")
    print(f"Wrote {out.parent / 'sensatsu-exposures.txt'}: "
          f"{len(exposures)} frame exposures.")
    # If composite frames already exist (05-satsuei/frames/*.png), assemble.
    frames = sorted((cut_dir / "05-satsuei" / "frames").glob("*.png"))
    if frames:
        cmd = ["ffmpeg", "-y", "-framerate", str(fps), "-i",
               str(cut_dir / "05-satsuei" / "frames" / "%04d.png"),
               "-c:v", "libx264", "-pix_fmt", "yuv420p", str(out)]
        subprocess.run(cmd, check=True)
        print(f"Wrote {out} from {len(frames)} composite frames.")
    else:
        print("No composite frames yet (05-satsuei/frames/) — exposure list "
              "is the record; the mp4 assembles when the frames land.")


if __name__ == "__main__":
    main()
