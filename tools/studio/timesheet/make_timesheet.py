#!/usr/bin/env python3
"""Generate the paper timesheet template (CSV) for one cut.

Spec (STUDIO-STRUCTURE.md section 3.3, FREE-TOOLS.md section 3.2):
- 24 fps; one row = one frame; bold line every 24 rows = one second.
- One page = 6 seconds = 144 frames. Cut length as seconds+frames (e.g. 5+06).
- Columns: Title, Memo, Time, Genga, Frame count, SFX/dialogue, Douga,
  Camera, Sheet number; layer columns A, B, C, FG, FX.
- Genga column starts AND ends on a keyframe.

Usage: python3 make_timesheet.py [CUT] [SECONDS]
  Writes timesheet-template.csv (144 rows = 6 seconds) next to this script.
  For a longer cut, re-run with SECONDS and the rows extend (one 144-row page
  per 6 seconds, with a page-break marker row between pages).

This is the PAPER record. The LIVE timesheet is the Tahoma2D/OpenToonz X-sheet
(see FREE-TOOLS.md section 3.1); the Tahoma2D PDF export is the preferred
source when the cut lives there. A spreadsheet does not drive anything — someone
translates it into Blender keyframes / Tahoma2D cells by hand.
"""
import csv
import sys

FPS = 24
ROWS_PER_PAGE = 144  # 6 seconds @ 24 fps


def main():
    cut = sys.argv[1] if len(sys.argv) > 1 else "CUT"
    seconds = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    total_frames = seconds * FPS
    out = "timesheet-template.csv"
    header = ["Title", "Memo", "Time", "Genga", "Frame", "SFX/dialogue",
              "Douga", "Camera", "Sheet", "A", "B", "C", "FG", "FX"]
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow([f"TIMESHEET — {cut} — {seconds}s = {total_frames}f @ {FPS}fps"])
        w.writerow([f"Cut length: {seconds}+{total_frames % FPS:02d} "
                    f"({seconds} seconds + {total_frames % FPS} frames)"])
        w.writerow(header)
        for frame in range(1, total_frames + 1):
            sec = (frame - 1) // FPS
            f_in_sec = (frame - 1) % FPS
            # Bold line every 24 rows = one second: mark it in the Time column.
            time_cell = f"{sec}+{f_in_sec:02d}"
            if f_in_sec == 0:
                time_cell = f"== {sec}s =="
            w.writerow([cut if frame == 1 else "", "", time_cell,
                        "KEY" if frame in (1, total_frames) else "",
                        frame, "", "", "", 1, "", "", "", "", ""])
            if frame % ROWS_PER_PAGE == 0 and frame < total_frames:
                w.writerow([f"--- PAGE BREAK: end of page {frame // ROWS_PER_PAGE} "
                            f"(6s) ---"] + [""] * (len(header) - 1))
    print(f"Wrote {out}: {total_frames} frames, {seconds}s, "
          f"{(total_frames + ROWS_PER_PAGE - 1) // ROWS_PER_PAGE} page(s).")
    print("RULE: genga column starts AND ends on a keyframe — "
          "rows 1 and %d are marked KEY." % total_frames)


if __name__ == "__main__":
    main()
