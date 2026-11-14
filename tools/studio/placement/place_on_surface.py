#!/usr/bin/env python3
"""place_on_surface.py — MEASURED placement tool (Dream Girl studio).

Places an overlay image onto a measured flat surface in a plate image by its
FOUR CORNERS. No dragging, no eyeballing: the placement is four numbers
(the surface corners in plate pixels) and the math does the rest.

Method [PROVEN]: a homography is a 3x3 matrix mapping one plane to another;
four point correspondences are exactly enough (8 degrees of freedom).
OpenCV: cv2.getPerspectiveTransform(src 4 corners, dst 4 corners) +
cv2.warpPerspective. See research note PLACEMENT-RESEARCH.md for sources.

Usage:
  place_on_surface.py PLATE OVERLAY OUT --corners x1,y1 x2,y2 x3,y3 x4,y4
      [--inset N] [--shadow BLUR,OPACITY,DX,DY] [--record RECORD.json]

  --corners: the four corners of the surface ON THE PLATE, in pixels,
      in order: top-left, top-right, bottom-right, bottom-left.
      These are MEASURED (from a corner-detection pass, a field guide,
      or the layout), never guessed. The overlay's own four corners map
      onto them exactly.
  --inset N: shrink the destination quad toward its centre by N pixels
      on every side (a border between the overlay edge and the surface edge).
      0 = the overlay fills the measured quad edge to edge.
  --shadow: contact shadow under the overlay so it SITS on the surface
      instead of floating above it: BLUR px, OPACITY 0-1, offset DX,DY px.
  --record: write a JSON placement record (plate, overlay, corners, inset,
      shadow, output hash) — the audit trail for the placement.

The "sits on" check (own-eyes, after running): does the overlay read as
sitting ON the surface, in the surface's perspective, inside (or
deliberately sticking out of, per the cut's story) the surface bounds?
If it reads as floating or pasted straight-on, the corners are wrong —
re-measure, do not nudge by hand.
"""
import argparse
import hashlib
import json
import sys

import cv2
import numpy as np


def parse_point(s):
    x, y = s.split(",")
    return (float(x), float(y))


def inset_quad(quad, n):
    """Shrink a quad toward its centroid by n px along each edge normal."""
    if n == 0:
        return quad
    c = quad.mean(axis=0)
    out = []
    for p in quad:
        d = p - c
        L = np.hypot(d[0], d[1])
        out.append(p - d / L * n if L > 0 else p)
    return np.array(out, dtype=np.float32)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plate")
    ap.add_argument("overlay")
    ap.add_argument("out")
    ap.add_argument("--corners", nargs=4, required=True,
                    help="4 plate corners TL TR BR BL as x,y")
    ap.add_argument("--inset", type=float, default=0)
    ap.add_argument("--shadow", default=None,
                    help="BLUR,OPACITY,DX,DY e.g. 12,0.35,6,10")
    ap.add_argument("--record", default=None)
    args = ap.parse_args()

    plate = cv2.imread(args.plate, cv2.IMREAD_UNCHANGED)
    overlay = cv2.imread(args.overlay, cv2.IMREAD_UNCHANGED)
    if plate is None:
        sys.exit(f"cannot read plate {args.plate}")
    if overlay is None:
        sys.exit(f"cannot read overlay {args.overlay}")
    plate = cv2.cvtColor(plate, cv2.COLOR_BGR2BGRA) \
        if plate.shape[2] == 3 else plate
    overlay = cv2.cvtColor(overlay, cv2.COLOR_BGR2BGRA) \
        if overlay.shape[2] == 3 else overlay

    dst = np.array([parse_point(s) for s in args.corners], dtype=np.float32)
    dst = inset_quad(dst, args.inset)
    h, w = overlay.shape[:2]
    src = np.array([[0, 0], [w, 0], [w, h], [0, h]], dtype=np.float32)
    M = cv2.getPerspectiveTransform(src, dst)

    ph, pw = plate.shape[:2]
    warped = cv2.warpPerspective(overlay, M, (pw, ph),
                                  flags=cv2.INTER_LINEAR,
                                  borderMode=cv2.BORDER_TRANSPARENT)

    result = plate.copy()
    if args.shadow:
        blur, op, dx, dy = args.shadow.split(",")
        blur, op, dx, dy = int(blur), float(op), int(dx), int(dy)
        alpha = warped[:, :, 3:4].astype(np.float32) / 255.0
        shadow = np.zeros((ph, pw, 4), dtype=np.uint8)
        shadow[:, :, 3] = (alpha[:, :, 0] * 255 * op).astype(np.uint8)
        shadow = cv2.GaussianBlur(shadow, (0, 0), blur)
        Mshift = np.float32([[1, 0, dx], [0, 1, dy]])
        shadow = cv2.warpAffine(shadow, Mshift, (pw, ph))
        sa = shadow[:, :, 3:4].astype(np.float32) / 255.0
        result[:, :, :3] = (result[:, :, :3] * (1 - sa)
                           + shadow[:, :, :3] * sa).astype(np.uint8)

    wa = warped[:, :, 3:4].astype(np.float32) / 255.0
    result[:, :, :3] = (result[:, :, :3] * (1 - wa)
                        + warped[:, :, :3] * wa).astype(np.uint8)
    result[:, :, 3] = 255
    cv2.imwrite(args.out, cv2.cvtColor(result, cv2.COLOR_BGRA2BGR))

    digest = hashlib.sha256(open(args.out, "rb").read()).hexdigest()[:16]
    print(f"plate {args.plate} {pw}x{ph}")
    print(f"overlay {args.overlay} {w}x{h}")
    print("dst corners (TL TR BR BL):")
    for p in dst:
        print(f"  {p[0]:.1f},{p[1]:.1f}")
    print(f"inset {args.inset}  homography rows: {M[0].tolist()}")
    print(f"wrote {args.out} sha256:{digest}")
    if args.record:
        rec = {"plate": args.plate, "overlay": args.overlay,
               "corners": [[float(x), float(y)] for x, y in dst],
               "inset": args.inset, "shadow": args.shadow,
               "output": args.out, "sha256_16": digest,
               "homography": M.tolist()}
        with open(args.record, "w") as f:
            json.dump(rec, f, indent=2)
        print(f"record {args.record}")


if __name__ == "__main__":
    main()
