#!/usr/bin/env python3
"""Generate CUT 108 full-cut gate docs from the assembly MAP:
- gate/FRAME-MAP.md (240 rows) and gate/timesheet.csv (same data as CSV).
Run: python3 gen_docs.py
"""
import importlib.util
import os

BASE = os.path.dirname(os.path.abspath(__file__))
GATE = os.path.join(BASE, "gate")

spec = importlib.util.spec_from_file_location(
    "build108_full", os.path.join(BASE, "build108-full.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
MAP = mod.MAP  # [(beat, grid, cell, exposure)]

def main():
    os.makedirs(GATE, exist_ok=True)
    rows = []
    f = 1
    for beat, grid, cell, exp in MAP:
        rows.append((f, f + exp - 1, beat, grid, cell))
        f += exp
    assert f - 1 == 480 and len(rows) == 240
    with open(os.path.join(GATE, "FRAME-MAP.md"), "w") as fh:
        fh.write("# FRAME MAP — CUT 108 (FULL CUT, Beats A+B+C)\n\n")
        fh.write("240 unique drawings, twos, f001-480 (20.0s). "
                 "Beat C (f385-480) from the Beat C follow-up lane.\n\n")
        fh.write("frame_start,frame_end,beat,grid,cell\n")
        for s, e, b, g, c in rows:
            fh.write(f"{s:03d},{e:03d},{b},{g},{c}\n")
    with open(os.path.join(GATE, "timesheet.csv"), "w") as fh:
        fh.write("frame_start,frame_end,beat,grid,cell\n")
        for s, e, b, g, c in rows:
            fh.write(f"{s:03d},{e:03d},{b},{g},{c}\n")
    print(f"FRAME-MAP.md + timesheet.csv: {len(rows)} rows, f001-480")

if __name__ == "__main__":
    main()
