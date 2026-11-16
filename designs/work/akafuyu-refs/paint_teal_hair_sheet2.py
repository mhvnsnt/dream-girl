#!/usr/bin/env python3
"""Paint the Sheet 2 slimmer views' hair teal (for the TEAL slimmer v1).

Janae-way fix: the source is the APPROVED Sheet 2 slimmer v1 sheet
(SHA ae4531ff...), NOT the rejected MAIN slimmer. The four views were
cropped out of the sheet itself (the individual r6 files are NOT the
sheet's views — pixel comparison proved the sheet's FRONT has no ENORY
label / white pelvic drip / hip scribble, and its 3-4 + SIDE are
full-body WITH boots while r6 are mid-thigh crops). Sources live in
barebody-teal/s2/ (s2-{view}-src.png), cropped from the sheet with the
measured figure bboxes + 15px margin.

Hair here is BRIGHT pink/red, not dark — so the dark-pixel test from
paint_teal_hair_back.py does NOT apply. Measured (2026-11-16):
- Hair core: median R 220-242, R-G 111-147, R-B 100-114.
- Face: skin R-G ~25, blush max R-G ~67, lips not a distinct saturated
  band. So a CORE test of R-G > 90 cleanly separates hair from face.
- Light hair highlight strands: R-G 60-90. Caught by a LIGHT tier, but
  ONLY where adjacent to core hair (dilated core mask) and OUTSIDE the
  face box, so blush / breast shading / areolas (light pink, R-G < 60)
  are never painted.
- Hair vertical extent: FRONT ends ~y280, 3-4 ~y300, SIDE ~y280,
  BACK ~y280. Hair regions are capped just below that.
- The BACK's white butt-lighting spots are BELOW the hair region and
  near-white (R-G ~0) — they are NOT painted (Jay: they are lighting,
  depth/volume/mass, GOOD).

Teal + scale: same CORRECTED method as paint_teal_hair_back.py —
TEAL (75,133,145), scale = clip(0.55 + 0.75 * (lum / TEAL_LUM), 0.55,
1.6). Do NOT paint the glasses on — the stage-2 prompt adds them.

Outputs: barebody-teal/s2/s2-{view}-teal-src.png + a check composite
s2-{view}-check.png (original | painted | mask) for eye-verification
BEFORE any Horde submission.
"""
import numpy as np
from PIL import Image

D = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-teal/s2"
TEAL = np.array([75.0, 133.0, 145.0])
TEAL_LUM = 0.299 * 75 + 0.587 * 133 + 0.114 * 145

# Per-view: hair region y-cap, face box (light-tier exclusion only).
# Coords are in the s2-{view}-src.png crop space.
VIEWS = {
    "front": {"src": "s2-front-src.png", "y_cap": 300,
              "face": (115, 50, 215, 185)},
    "3-4": {"src": "s2-3-4-src.png", "y_cap": 330,
            "face": (110, 25, 215, 170)},
    "side": {"src": "s2-side-src.png", "y_cap": 310,
             "face": (120, 35, 215, 165)},
    "back": {"src": "s2-back-src.png", "y_cap": 330,
             "face": None},
}


def dilate(mask, r=10):
    """Coarse dilation by r px (8 shifted ORs). Pure numpy, no scipy."""
    out = mask.copy()
    for dy in (-r, 0, r):
        for dx in (-r, 0, r):
            if dy == 0 and dx == 0:
                continue
            shifted = np.zeros_like(mask)
            y0s, y1s = max(0, dy), min(mask.shape[0], mask.shape[0] + dy)
            x0s, x1s = max(0, dx), min(mask.shape[1], mask.shape[1] + dx)
            y0d, y1d = max(0, -dy), min(mask.shape[0], mask.shape[0] - dy)
            x0d, x1d = max(0, -dx), min(mask.shape[1], mask.shape[1] - dx)
            shifted[y0d:y1d, x0d:x1d] = mask[y0s:y1s, x0s:x1s]
            out |= shifted
    return out


def paint(view, cfg):
    src = f"{D}/{cfg['src']}"
    im = Image.open(src).convert("RGB")
    a = np.array(im).astype(float)
    H, W = a.shape[:2]
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]

    region = np.zeros((H, W), dtype=bool)
    region[:cfg["y_cap"], :] = True

    # CORE hair: saturated pink-red (separates from face: blush max R-G ~67).
    core = (R > 150) & ((R - G) > 90) & ((R - B) > 60) & region
    # LIGHT tier: pale pink highlight strands — only adjacent to core hair
    # (dilated) and outside the face box, so blush/breast shading/areolas
    # (light pink, R-G < 60) are never painted.
    light = (R > 180) & ((R - G) > 60) & ((R - G) <= 90) & \
            ((R - B) > 40) & ((R - B) <= 60) & region
    near = dilate(core, 10)
    light &= near
    if cfg["face"] is not None:
        fx0, fy0, fx1, fy1 = cfg["face"]
        light[fy0:fy1, fx0:fx1] = False

    mask = core | light
    print(f"{view}: core {int(core.sum())} px, light {int(light.sum())} px, "
          f"total {int(mask.sum())} px")

    lum = 0.299 * R + 0.587 * G + 0.114 * B
    scale = np.clip(0.55 + 0.75 * (lum / TEAL_LUM), 0.55, 1.6)
    for c in range(3):
        a[:, :, c][mask] = np.clip(TEAL[c] * scale[mask], 0, 255)

    out = f"{D}/s2-{view}-teal-src.png"
    Image.fromarray(a.astype(np.uint8)).save(out)
    print("  SAVED", out)

    # Check composite: original | painted | mask (mask in teal on pink).
    orig = np.array(im)
    chk = np.zeros((H, W * 3, 3), dtype=np.uint8)
    chk[:, :W] = orig
    chk[:, W:2 * W] = a.astype(np.uint8)
    vis = np.full((H, W, 3), (255, 214, 232), dtype=np.uint8)
    vis[mask] = (75, 133, 145)
    chk[:, 2 * W:] = vis
    Image.fromarray(chk).save(f"{D}/s2-{view}-check.png")
    print("  CHECK", f"{D}/s2-{view}-check.png")


if __name__ == "__main__":
    for view, cfg in VIEWS.items():
        paint(view, cfg)
    print("DONE")
