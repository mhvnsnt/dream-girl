#!/usr/bin/env python3
"""Phase 2 — line work + layers for the AI Poster Pack V1.
- Line art: OpenCV bilateral filter -> Canny (median-based thresholds,
  sigma 0.33) -> morphological close. Black lines on white + transparent
  variant (alpha = line mask).
- Flat color: each pixel remapped to its nearest palette cluster center
  (from color-keys.json) — the recolorable layer.
- Background / character split: pixels assigned to a background-role cluster
  -> bg layer (rest transparent); everything else -> char layer.
- Swap demo: Sailor Moon background key #FA00A7 -> diary pink #FD62A3
  (the Dream Girl logo pink from v2_logo-v2.png), on the background layer
  by key match (Delta-E-ish tolerance in RGB), composited back over the
  character layer. Before/after side-by-side for own-eyes gating.
Honest limit (documented in COLOR-KEYS.md): AI posters have no true vector
line layer; the extracted lines are an edge map.
"""
import json, os
import numpy as np
import cv2
from PIL import Image

WORK = os.path.expanduser("~/workspace/_poster-color-keys-20261114/work")
PACK_DIR = os.path.expanduser("~/workspace/dream-girl/production/backgrounds/textures/posters-v2")
LAYERS = os.path.join(WORK, "layers")
os.makedirs(LAYERS, exist_ok=True)

data = json.load(open(os.path.join(WORK, "color-keys.json")))

def line_art(gray):
    v = np.median(gray)
    lo = int(max(0, (1.0 - 0.33) * v))
    hi = int(min(255, (1.0 + 0.33) * v))
    blur = cv2.bilateralFilter(gray, 9, 75, 75)
    edges = cv2.Canny(blur, lo, hi)
    kernel = np.ones((2, 2), np.uint8)
    edges = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel)
    return edges  # white lines on black

def palette_for(fname):
    return [tuple(c["rgb"]) for c in data["posters"][fname]["palette"]]

def bg_indices(fname):
    return [i for i, c in enumerate(data["posters"][fname]["palette"])
            if "background" in c["role"]]

def process(fname):
    img = Image.open(os.path.join(PACK_DIR, fname)).convert("RGB")
    arr = np.asarray(img)
    h, w, _ = arr.shape
    gray = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY)
    edges = line_art(gray)
    # line layer: black lines on white
    lines_w = np.where(edges > 0, 0, 255).astype(np.uint8)
    Image.fromarray(lines_w).save(os.path.join(LAYERS, fname.replace(".png", "-lines.png")))
    # transparent variant: alpha = line mask
    alpha = np.where(edges > 0, 255, 0).astype(np.uint8)
    rgba = np.zeros((h, w, 4), dtype=np.uint8)
    rgba[..., 3] = alpha
    Image.fromarray(rgba, "RGBA").save(os.path.join(LAYERS, fname.replace(".png", "-lines-alpha.png")))
    # flat color: nearest palette center per pixel (on a downsampled grid for speed, then upscaled nearest)
    pal = np.array(palette_for(fname), dtype=np.float64)
    small = np.asarray(img.resize((150, 213), Image.LANCZOS), dtype=np.float64).reshape(-1, 3)
    dist = ((small[:, None, :] - pal[None, :, :]) ** 2).sum(-1)
    lab = dist.argmin(1).reshape(213, 150)
    flat_small = pal[lab].astype(np.uint8)
    flat = Image.fromarray(flat_small).resize((w, h), Image.NEAREST)
    flat.save(os.path.join(LAYERS, fname.replace(".png", "-flat.png")))
    # background / character split (full-res assignment, chunked)
    bg_idx = set(bg_indices(fname))
    full = arr.reshape(-1, 3).astype(np.float64)
    bg_mask = np.zeros(len(full), dtype=bool)
    for i in range(0, len(full), 100000):
        chunk = full[i:i+100000]
        d = ((chunk[:, None, :] - pal[None, :, :]) ** 2).sum(-1)
        l = d.argmin(1)
        bg_mask[i:i+100000] = np.array([x in bg_idx for x in l])
    bg_mask = bg_mask.reshape(h, w)
    bg = np.zeros((h, w, 4), dtype=np.uint8)
    bg[..., :3] = arr
    bg[..., 3] = np.where(bg_mask, 255, 0).astype(np.uint8)
    Image.fromarray(bg, "RGBA").save(os.path.join(LAYERS, fname.replace(".png", "-bg.png")))
    ch = np.zeros((h, w, 4), dtype=np.uint8)
    ch[..., :3] = arr
    ch[..., 3] = np.where(~bg_mask, 255, 0).astype(np.uint8)
    Image.fromarray(ch, "RGBA").save(os.path.join(LAYERS, fname.replace(".png", "-char.png")))
    return edges

def swap_demo():
    """Sailor Moon bg #FA00A7 -> diary pink #FD62A3 (logo pink)."""
    fname = "v2_sailor-moon.png"
    img = Image.open(os.path.join(PACK_DIR, fname)).convert("RGB")
    arr = np.asarray(img).astype(np.float64)
    old = np.array([250, 0, 167], dtype=np.float64)   # canonical Sailor Moon pink key
    new = np.array([253, 98, 163], dtype=np.float64)  # #FD62A3 diary/logo pink
    # distance to the key in RGB; swap where close (tolerance 60) — keeps the
    # moon, wand, stars and character untouched (they are far from the key).
    d = np.sqrt(((arr - old) ** 2).sum(-1))
    mask = d < 60
    out = arr.copy()
    # preserve the original shading: shift each swapped pixel by (new - old)
    out[mask] = np.clip(arr[mask] + (new - old), 0, 255)
    swapped = Image.fromarray(out.astype(np.uint8))
    swap_dir = os.path.join(LAYERS, "swap-sailor-moon")
    os.makedirs(swap_dir, exist_ok=True)
    swapped.save(os.path.join(swap_dir, "v2_sailor-moon-swapped-bg-FD62A3.png"))
    # before/after side-by-side
    comp = Image.new("RGB", (600 * 2 + 30, 850 + 60), (24, 24, 28))
    comp.paste(img, (0, 60))
    comp.paste(swapped, (630, 60))
    from PIL import ImageDraw, ImageFont
    dr = ImageDraw.Draw(comp)
    try:
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
    except Exception:
        f = ImageFont.load_default()
    dr.text((20, 16), "BEFORE — bg #FA00A7", font=f, fill=(255, 255, 255))
    dr.text((650, 16), "AFTER — bg #FD62A3", font=f, fill=(255, 255, 255))
    comp.save(os.path.join(swap_dir, "swap-sailor-moon-before-after.jpg"), quality=90)
    frac = float(mask.mean()) * 100
    print(f"swap: {frac:.1f}% of pixels swapped (bg key #FA00A7 -> #FD62A3)")
    return frac

def main():
    for fname in sorted(data["posters"]):
        process(fname)
        print("layers:", fname)
    swap_demo()
    print("LAYERS DONE:", len(os.listdir(LAYERS)), "entries in", LAYERS)

if __name__ == "__main__":
    main()
