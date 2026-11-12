#!/usr/bin/env python3
"""v2 repairs for Ozzie bare pieces (successor lane, 2026-11-12 ~22:30 CT).
Findings from own-eyes gate of v1 assemblies:
 1. BACK TORSO: 4 suspender-buckle ghosts survive (rect outlines + Telea halo)
    at (238,540),(566,543),(235,668),(559,673). Mask generous rects, Telea-fill.
 2. FRONT+BACK TORSO: white wedge bites at the side edges where vest panels
    were cut (no skin was ever drawn under the panels). Fill via morphological
    closing of the alpha silhouette (holes = closed - original), Telea radius 25.
    Flat-grey fill is honest: it reads as shaded skin at assembly scale, and the
    GP-overlay redraw pass remains the true fix for the missing skin.
 3. FOREARMS (all 4): wrist chain band is a flat grey rectangle with hard edges
    + dark edge blobs (gradient fill from separate_bracelet). Re-fill the band
    with Telea from surrounding skin, feather the top edge 8px.
 4. Assembly ELBOW_DY 18 -> 2 (measured: upperarm bottom y839, forearm top
    y830 at native placement; +18 opened a 9px elbow gap in v1).
usage: fix_torso_v2.py
"""
import hashlib, os
from PIL import Image
import numpy as np, cv2

BB = "pieces/bare-body"

def load(p):
    return np.array(Image.open(p).convert("RGBA"))

def save(a, p):
    Image.fromarray(a, "RGBA").save(p)
    h = hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
    print(f"{p}: {os.path.getsize(p)} B sha256:{h}")

def hole_fill(a, kernel):
    """Fill transparent bites inside the closed silhouette; Telea-inpaint."""
    alpha = (a[:, :, 3] > 10).astype(np.uint8)
    kern = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel, kernel))
    closed = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, kern)
    holes = (closed == 1) & (alpha == 0)
    print(f"  holes px={int(holes.sum())} kernel={kernel}")
    if not holes.any():
        return a, holes
    mask = np.where(holes, 255, 0).astype(np.uint8)
    rgb = cv2.inpaint(a[:, :, :3], mask, 25, cv2.INPAINT_TELEA)
    out = a.copy()
    out[:, :, :3] = rgb
    out[holes, 3] = 255
    return out, holes

def rect_mask(shape, rects, dilate=12):
    m = np.zeros(shape[:2], np.uint8)
    for (x, y, w, h) in rects:
        cv2.rectangle(m, (x, y), (x + w, y + h), 255, -1)
    if dilate:
        m = cv2.dilate(m, np.ones((dilate, dilate), np.uint8))
    return m

# --- 1+2. BACK TORSO: buckles + holes ---
p = f"{BB}/DG_OZZIE_BARE_TORSO_BACK.png"
a = load(p)
buckles = [(230, 532, 60, 56), (558, 535, 60, 56),
           (227, 660, 56, 50), (545, 665, 60, 50)]
bm = rect_mask(a.shape, buckles, dilate=12)
op = a[:, :, 3] > 10
bm = bm & op  # only where torso exists
print("back torso buckle mask px:", int((bm > 0).sum()))
rgb = cv2.inpaint(a[:, :, :3], bm, 18, cv2.INPAINT_TELEA)
a[:, :, :3] = rgb
a, holes = hole_fill(a, 41)
save(a, p)

# --- 2. FRONT TORSO: holes only ---
p = f"{BB}/DG_OZZIE_BARE_TORSO_FRONT.png"
a = load(p)
a, holes = hole_fill(a, 61)
save(a, p)

# --- 3. FOREARMS: wrist band Telea re-fill, feathered top edge ---
for view in ("FRONT", "BACK"):
    for side in ("L", "R"):
        p = f"{BB}/DG_OZZIE_BARE_FOREARM_{side}_{view}.png"
        if not os.path.exists(p):
            print("missing", p); continue
        a = load(p)
        rgb = a[:, :, :3].astype(np.float32)
        lum = 0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2]
        op = a[:, :, 3] > 10
        ys = np.arange(a.shape[0])[:, None]
        band = op & (ys >= 935) & (ys <= 1025)
        chain = op & (ys >= 930) & (ys <= 1060) & ((lum > 160) | (lum < 75))
        chain = cv2.dilate(chain.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        mask = np.where(band | chain, 255, 0).astype(np.uint8)
        print(f"{os.path.basename(p)}: band px={int(band.sum())} chain px={int(chain.sum())}")
        filled = cv2.inpaint(a[:, :, :3], mask, 12, cv2.INPAINT_TELEA).astype(np.float32)
        orig = a[:, :, :3].astype(np.float32)
        # feather: full fill inside band, ramp to original over y 927-943
        out = orig.copy()
        out[band] = filled[band]
        for y in range(927, 944):
            t = (y - 927) / 16.0
            row = band[y]
            out[y, row] = (1 - t) * filled[y, row] + t * orig[y, row]
        a[:, :, :3] = np.clip(out, 0, 255).astype(np.uint8)
        save(a, p)
print("done")
