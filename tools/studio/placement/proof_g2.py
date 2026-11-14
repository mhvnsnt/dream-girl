#!/usr/bin/env python3
"""proof_g2.py — prove place_on_surface.py on the real G2 case.

Measured input (from measure_quad.py on plate_diary_open.png, 896x512):
  left page of the open book, TL TR BR BL:
  P = (437,182) (684,81) (789,243) (527,334)

The photo (refs/tammy-photo.png, 375x460, portrait) is fitted onto the
page by DERIVATION from the measured quad — no hand-picked corners:
  - photo top-left = page TL + 8% along the top edge + 6% down the left edge
  - photo width  = 52% of the page top-edge length, along the top edge
  - photo height = width / (375/460), along the left-edge direction
Proof A (neat): the photo sits ON the page, inside the bounds.
Proof B (slide story, owner 2026-11-14 ~14:20 CT): the same quad
  translated (-25,+30) px — the loose photo slid and now sticks out past
  the page's bottom-left edge. The tool is neutral; the STORY picks the
  corners. Both proofs get a contact shadow and a JSON placement record.
"""
import json
import subprocess

import numpy as np

P = np.array([[437, 182], [684, 81], [789, 243], [527, 334]], dtype=float)
top = P[1] - P[0]
left = P[3] - P[0]
top_len = np.hypot(*top)
w = 0.52 * top_len
h = w / (375 / 460)
tl = P[0] + 0.08 * top + 0.06 * left
wvec = top / top_len * w
hvec = left / np.hypot(*left) * h
Q = np.array([tl, tl + wvec, tl + wvec + hvec, tl + hvec])
print("page quad P:", P.tolist())
print("photo quad Q (neat):", [[round(x, 1), round(y, 1)] for x, y in Q])
Qslide = Q + np.array([-25, 30])
print("photo quad Q (slide):", [[round(x, 1), round(y, 1)] for x, y in Qslide])

plate = "/home/hatch/workspace/_cut001r-002r-production-20261114/work/final/plate_diary_open.png"
photo = "/home/hatch/workspace/_cut001r-002r-production-20261114/work/refs/tammy-photo.png"
for name, quad in (("neat", Q), ("slide", Qslide)):
    corners = [f"{x:.1f},{y:.1f}" for x, y in quad]
    out = f"/home/hatch/workspace/_real-studios-deepdive-20261114/work/proof_g2_{name}.png"
    rec = f"/home/hatch/workspace/_real-studios-deepdive-20261114/work/proof_g2_{name}.json"
    r = subprocess.run(["python3", "place_on_surface.py", plate, photo, out,
                        "--corners", *corners,
                        "--shadow", "10,0.35,5,8", "--record", rec],
                       capture_output=True, text=True)
    print(r.stdout)
    if r.returncode != 0:
        print(r.stderr)
