#!/usr/bin/env python3
"""Assemble Ozzie Transformation v2 — 288f @ 24fps (12.0s), all 2D.
Pipes raw frames straight to ffmpeg (NO intermediate PNGs — disk quota wall).

Frame map v2 (single source of truth, from CHECKPOINT.md):
  A f1-36:    A c01-c12 on 3s (B&W base front)
  B f37-60:   B-r2 c07-c12 on 4s (TQ unfurl, mane moderate->full)
  TQ f61-72:  B v1 c10-c12 on 4s (TQ walking return, wig settled)
  E f73-98:   E-r2 c01-c12 + E v1 c12 on 2s (front return, wigged, cocky)
  F f99-122:  hat-in: drop f99-110 (12f, E-r2 c12 at 88% + hat piece ease-in)
              + hold f111-122 (12f, landed frame held — F-r2 c10-c12 NOT used:
              they wear the Scream tee, an outfit break vs the bare-chested base)
  G f123-158: G c01-c12 on 3s (BW Beauway front)
  C f159-194: Grid C c01-c12 on 3s (2D zombie change, reuse)
  I f195-221: I c01-c09 on 3s (DB front reveal)
  Hold f222-288: I c09, 67f (DB end hold)

Output: proof/ozzie-transformation-v2.mp4 (1280x1280, 24fps, yuv420p).
Canvas: 1280x1280, bg (195,185,188) to match the normalized cells' canvas.
"""
import os
import subprocess
import hashlib
import numpy as np
from PIL import Image

W = H = 1280
CANVAS = (195, 185, 188)
PROOF = "proof/ozzie-transformation-v2.mp4"

def cells(d, names):
    return [os.path.join("cells", d, n + ".png") for n in names]

SEGMENTS = []
SEGMENTS += [(p, 3) for p in cells("grid-a", [f"c{i:02d}" for i in range(1, 13)])]
SEGMENTS += [(p, 4) for p in cells("grid-b-r2", [f"c{i:02d}" for i in range(7, 13)])]
SEGMENTS += [(p, 4) for p in cells("grid-b", ["c10", "c11", "c12"])]
SEGMENTS += [(p, 2) for p in cells("grid-e-r2", [f"c{i:02d}" for i in range(1, 13)])]
SEGMENTS += [("cells/grid-e/c12.png", 2)]
SEGMENTS += [("HAT_DROP", 12)]
SEGMENTS += [("HAT_HOLD", 12)]  # hold the landed frame (E-r2 c12 + hat on).
# NOTE: F-r2 c10-c12 were the planned settle, but they wear the SCREAM TEE
# (Beauway outfit) while the drop base is BARE-CHESTED — an outfit break.
# The hold keeps one consistent outfit/pose. F-r2 c10-c12 stay UNUSED.
SEGMENTS += [(p, 3) for p in cells("grid-g", [f"c{i:02d}" for i in range(1, 13)])]
SEGMENTS += [(p, 3) for p in cells("grid-c", [f"c{i:02d}" for i in range(1, 13)])]
SEGMENTS += [(p, 3) for p in cells("grid-i", [f"c{i:02d}" for i in range(1, 10)])]
SEGMENTS += [("cells/grid-i/c09.png", 67)]

TOTAL = sum(n for _, n in SEGMENTS)
assert TOTAL == 288, f"frame map totals {TOTAL}, not 288"

HAT_PATH = "pieces/hat-f-r2.png"
BASE_CELL = "cells/grid-e-r2/c12.png"
BASE_SCALE = 0.88          # matches F-r2 c10 body scale (1014px vs c10 1012px)
# E-r2 c12 pink region (figure bg): rows 64-1215, cols 77-1201. Crop to it so the
# pink blends with the frame bg (no inset box, no grey band).
PINK_BOX = (77, 64, 1202, 1216)   # (left, upper, right, lower) in the 1280 cell
FRAME_BG = (255, 203, 225)        # measured most-common pink in the E-r2 c12 cell
HAT_CONTENT_H = 139               # visible hat height, matching F-r2 c10 hat (y64-203)
HAT_LANDED_TOP = 79               # content (crown) top when landed; brim overlaps
# the wig crown by ~13px so the hat sits ON the head (measured: hat brim y202,
# wig starts y205 — a 3px gap reads as floating; +15px overlap fixes it).
HAT_CENTER_X = 640                # content center x when landed
HEAD_TOP_Y = 203                  # E-r2 c12 head top after paste (brim lands here)

def paste_rgba_clipped(base, overlay, x, y):
    ow, oh = overlay.size
    sx0 = max(0, -x); sy0 = max(0, -y)
    sx1 = min(ow, W - x); sy1 = min(oh, H - y)
    if sx1 <= sx0 or sy1 <= sy0:
        return base
    crop = overlay.crop((sx0, sy0, sx1, sy1))
    base.paste(crop, (x + sx0, y + sy0), crop)
    return base

def make_hat_drop_frame(drop_idx):
    """drop_idx 0..11. Ease-in (t^2): slow start, accelerating fall.
    Base = E-r2 c12 cropped to its pink region, scaled 0.88, pasted so the
    head top sits at y=203 (matches F-r2 c10's head/hat geometry, so the cut
    to the settle is seamless for the hat). Frame bg = diary pink so the
    figure's pink blends — no inset box, no grey band."""
    cell = Image.open(BASE_CELL).convert("RGB")
    crop = cell.crop(PINK_BOX)  # pink region only (1152x1124 incl. figure)
    sw = int(round(crop.size[0] * BASE_SCALE))
    sh = int(round(crop.size[1] * BASE_SCALE))
    cell_s = crop.resize((sw, sh), Image.LANCZOS)
    frame = Image.new("RGB", (W, H), FRAME_BG)
    ox = (W - sw) // 2
    oy = HEAD_TOP_Y  # head top (top of cropped image) lands at y=203
    frame.paste(cell_s, (ox, oy))
    hat = Image.open(HAT_PATH).convert("RGBA")
    # Scale by CONTENT height (alpha bbox), not piece size — the piece has
    # transparent padding. Content bbox measured: y0-59, x0-118 (60x119 in 122x63).
    a = np.array(hat)[..., 3]
    ys, xs = np.where(a > 0)
    cy0, cy1, cx0, cx1 = ys.min(), ys.max(), xs.min(), xs.max()
    content_h = cy1 - cy0 + 1
    s = HAT_CONTENT_H / content_h
    hw = int(round(hat.size[0] * s)); hh = int(round(hat.size[1] * s))
    hat = hat.resize((hw, hh), Image.LANCZOS)
    # content center x in the resized piece, and content top offset
    content_cx = int(round(((cx0 + cx1) / 2.0) * s))
    content_top_off = int(round(cy0 * s))
    landed_x = HAT_CENTER_X - content_cx
    landed_top = HAT_LANDED_TOP - content_top_off
    start_top = -hh  # hat fully above the frame (bottom at y=0)
    t = drop_idx / 11.0
    top = int(round(start_top + (landed_top - start_top) * (t * t)))
    frame = paste_rgba_clipped(frame, hat, landed_x, top)
    return frame

def main():
    os.makedirs("proof", exist_ok=True)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", "24", "-i", "-",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
           "-movflags", "+faststart", PROOF]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    f = 0
    cache = {}
    for path, n in SEGMENTS:
        for k in range(n):
            if path == "HAT_DROP":
                img = make_hat_drop_frame(k)
            elif path == "HAT_HOLD":
                img = make_hat_drop_frame(11)  # landed frame, held
            else:
                if path not in cache:
                    im = Image.open(path).convert("RGB")
                    if im.size != (W, H):
                        im = im.resize((W, H), Image.LANCZOS)
                    cache[path] = im
                img = cache[path]
            proc.stdin.write(img.tobytes())
            f += 1
    proc.stdin.close()
    proc.wait()
    assert proc.returncode == 0, f"ffmpeg failed rc={proc.returncode}"
    print(f"wrote {f} frames -> {PROOF}")
    size = os.path.getsize(PROOF)
    sha = hashlib.sha256(open(PROOF, "rb").read()).hexdigest()
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                            "format=duration", "-show_entries", "stream=nb_frames,width,height,r_frame_rate",
                            "-of", "default=noprint_wrappers=1", PROOF],
                           capture_output=True, text=True, check=True)
    print(f"size: {size} B  sha256: {sha}")
    print(probe.stdout)

if __name__ == "__main__":
    main()
