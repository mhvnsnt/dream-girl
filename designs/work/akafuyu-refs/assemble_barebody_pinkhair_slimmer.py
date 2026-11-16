#!/usr/bin/env python3
"""Assemble the Akafuyu bare-body Sheet 2 (PINK/RED, SLIMMER) v1.

Best views (eye-verified, 2026-11-15):
  FRONT = front-r6.png       (stage-2 on the cleaned r4; vulva + breasts drawn)
  3-4   = 3-4-r6.png         (stage-2 on the cleaned r4; vulva + breast drawn)
  SIDE  = side-r6.png        (fresh from the de-lined prep, d0.45; no butterflies)
  BACK  = back-r2-clean.png  (r2 with the red dots painted out)
Title marks the physique: PHYSIQUE: SLIMMER.
"""
import sys
sys.path.insert(0, "/home/hatch/workspace/dream-girl-fresh/tools/image-routes")
from barebody_sheet import assemble_sheet

D = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-pinkhair-slimmer"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-barebody-sheet-pinkhair-slimmer-v1.jpg"

views = {
    "front": D + "/front-r6.png",
    "3-4": D + "/3-4-r6.png",
    "side": D + "/side-r6.png",
    "back": D + "/back-r2-clean.png",
}
out = assemble_sheet(views, OUT, "AKAFUYU — PINK/RED HAIR — PHYSIQUE: SLIMMER")
print("ASSEMBLED:", out)
