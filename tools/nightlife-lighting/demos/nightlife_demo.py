#!/usr/bin/env python3
"""Nightlife lighting DEMO lane — Dream Girl.

Extends the port lane's Level 3 proof (nightlife_level3.py) with the
system-spec layers it did not have:
  - AO layer (03-ambient-occlusion.md): rooftop row — band 9-14px
    (0.7-1.1% of 1280px height), contact line 2px, darken 15-20%
    (18% deepest, 25% at the contact line), two-shape (contact line +
    occlusion gradient), its own multiply layer, CONSTANT across the
    beat-sync clip. Plus floor-join AO under the railing line.
  - Bloom (04-lighting-pass.md): threshold HIGH — brights only
    (>0.72 blur 6 cyan-tinted Add 0.35, kept from Level 3) + hot-core
    bloom (>0.88 blur 14 Add 0.20 white). Only the brightest bloom.
  - Haze / volumetric shafts (04): replaces the PIL gradient-fan DRAFT
    (M6). Two parallel-slanting shafts (07 paralleling rule), soft
    edges, brighter at the source, fading with distance, INTERRUPTED
    by the character mask, + a faint haze veil. One strong shaft
    (cyan, 0.28) + one faint shaft (pink, 0.12).
  - Skin-protect: the Level 3 proof left the face slightly mauve
    (B 62->77). Blend skin pixels' blue channel 30% back toward the
    original frame. Measured + logged, never lightened overall.
  - Beat-sync wash/rim/beam (02): applied per output frame on top of
    the shared base so AO + practicals stay byte-identical while the
    colour moves.

Base pipeline (per unique source frame, computed ONCE):
  grade (F-I2 0.85,0.95,1.2) -> PROVISIONAL LUT-12 33^3 -> AO multiply
  -> pink sky (steady practical, hot pink Screen 0.45 top-45%) -> bloom
  -> haze shafts + veil -> skin-protect.
Demo 1 = base + V3 rim (gold inner + cyan outer).
Demo 2 = base + key wash (Screen, crossfade on the bar line) + key rim
  (re-colours with the key) + moving-head beam sweep (position only)
  + per-beat pulse (intensity only, +/-15% sine).
LUT engine + character mask copied from nightlife_level3.py (port lane),
credited there to cape-jones apply_compositor.py.
"""
import os, sys, json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

PORT = os.path.expanduser("~/workspace/_nightlife-port-20261112")
LUT_PATH = os.path.join(PORT, "stage/tools/nightlife-lighting/luts-33-upgraded-provisional/lut-33-neon-alley-pink-cyan.cube")
SRC_CLIP = os.path.expanduser("~/workspace/_valerie-007-clips2-20261112/finals/valerie-007-r2-clip1-rooftop.mp4")

# --- LUT engine, copied verbatim from cape-jones apply_compositor.py via nightlife_level3.py ---
def parse_cube(path):
    size = None; rows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("LUT_3D_SIZE"):
                size = int(line.split()[1]); continue
            if line.startswith(("DOMAIN_", "TITLE", "LUT_1D", "LUT_3D")):
                continue
            parts = line.split()
            if len(parts) == 3:
                rows.append([float(x) for x in parts])
    if size is None or len(rows) != size ** 3:
        raise ValueError(f"bad .cube {path}")
    return np.array(rows, dtype=np.float32).reshape(size, size, size, 3), size

def apply_lut_chunked(img_rgb, lut, size):
    arr = img_rgb.astype(np.float32) / 255.0
    out = np.empty_like(arr); scale = size - 1
    for y0 in range(0, arr.shape[0], 128):
        chunk = arr[y0:y0 + 128]
        x = chunk * scale
        x0 = np.floor(x).astype(np.int32); x1 = np.minimum(x0 + 1, scale)
        f = x - x0
        r0, g0, b0 = x0[..., 0], x0[..., 1], x0[..., 2]
        r1, g1, b1 = x1[..., 0], x1[..., 1], x1[..., 2]
        fr, fg, fb = f[..., 0], f[..., 1], f[..., 2]
        acc = np.zeros_like(chunk)
        for db, wb in ((b0, 1 - fb), (b1, fb)):
            for dg, wg in ((g0, 1 - fg), (g1, fg)):
                for dr, wr in ((r0, 1 - fr), (r1, fr)):
                    w = (wb * wg * wr)[..., None]
                    acc += w * lut[db, dg, dr]
        out[y0:y0 + 128] = acc
    return np.clip(out * 255.0, 0, 255).astype(np.uint8)

def screen(a, b):
    return 1.0 - (1.0 - a) * (1.0 - b)

def build_character_mask(rgb):
    arr = rgb.astype(np.float32); H, W, _ = arr.shape
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    dark = lum < 90
    skin = (r > b + 25) & (r > 60) & (r < 190) & (g > 35) & (g < 150)
    m = dark | skin
    band = np.zeros((H, W), dtype=bool)
    band[int(H * 0.02):int(H * 0.98), int(W * 0.05):int(W * 0.95)] = True
    m &= band
    m = ndimage.binary_closing(m, iterations=3)
    m = ndimage.binary_opening(m, iterations=2)
    m = ndimage.binary_fill_holes(m)
    lab, n = ndimage.label(m)
    if n == 0:
        return None, None, {"reason": "no components"}
    sizes = ndimage.sum_labels(np.ones_like(lab), lab, range(1, n + 1))
    k = int(np.argmax(sizes)) + 1
    m = lab == k
    m = ndimage.binary_closing(m, iterations=2)
    mask_full = m.copy()  # TRUE silhouette, no railing cut — used for every
    # (~mask)-stencilled layer (AO, pink sky, shafts, beam). The cut below is
    # rim-only: a rectangular step in a stencil draws a fake rectangle of
    # light (shafts/beam turn on/off across the step). See demo-lane notes.
    RAIL_Y = int(H * 0.762)
    row = m[max(0, RAIL_Y - 2), :]
    xs_row = np.where(row)[0]
    if len(xs_row):
        mid = (xs_row > W * 0.25) & (xs_row < W * 0.75)
        cand = xs_row[mid] if mid.any() else xs_row
        breaks = np.where(np.diff(cand) > 1)[0]
        starts = np.r_[0, breaks + 1]; ends = np.r_[breaks, len(cand) - 1]
        k = int(np.argmax(ends - starts))
        bx0, bx1 = int(cand[starts[k]]) - 12, int(cand[ends[k]]) + 12
        keep = np.ones((H, W), dtype=bool)
        keep[RAIL_Y:, :] = False
        keep[RAIL_Y:, max(0, bx0):min(W, bx1 + 1)] = True
        m &= keep
    cov = float(m.mean())
    ys, xs = np.where(m)
    info = {"coverage": cov, "bbox": (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())), "components": int(n),
            "cut": {"rail_y": RAIL_Y, "bx0": int(bx0) if len(xs_row) else 0, "bx1": int(bx1) if len(xs_row) else 0}}
    if not (0.03 < cov < 0.65):
        return None, None, {"reason": f"coverage {cov:.3f} outside 0.03-0.65", **info}
    return m, mask_full, info

def cut_geometry(mask):
    """Measure the railing-cut rectangle the mask builder imposed, from the
    mask itself. Above RAIL_Y the mask is the full figure; below it only the
    boot x-band survives. On frames whose camera has moved (close-ups), that
    step is NOT the railing — it is a fake rectangle the rim would trace.
    Returns (rail_y, bx0, bx1, truncated) or None."""
    H, W = mask.shape
    RAIL_Y = int(H * 0.762)
    xs = np.where(mask[RAIL_Y + 2, :])[0]
    if len(xs) == 0:
        return None
    mid = (xs > W * 0.25) & (xs < W * 0.75)
    cand = xs[mid] if mid.any() else xs
    breaks = np.where(np.diff(cand) > 1)[0]
    starts = np.r_[0, breaks + 1]; ends = np.r_[breaks, len(cand) - 1]
    k = int(np.argmax(ends - starts))
    bx0, bx1 = int(cand[starts[k]]), int(cand[ends[k]])
    xa = np.where(mask[RAIL_Y - 2, :])[0]
    w_above = (int(xa.max()) - int(xa.min())) if len(xa) else 0
    truncated = (bx1 - bx0) < 0.7 * max(w_above, 1)
    return {"rail_y": RAIL_Y, "bx0": bx0, "bx1": bx1, "truncated": bool(truncated)}

def ao_layer(mask, H, W):
    """Two-shape AO, rooftop row (03 §3): band 12px, contact 2px,
    darken 18% deepest / 25% at contact. Multiply factor map (1.0 = no AO)."""
    d = ndimage.distance_transform_edt(mask)  # px inside mask from edge
    factor = np.ones((H, W), dtype=np.float32)
    contact = mask & (d <= 2)
    factor[contact] = 0.75
    band = mask & (d > 2) & (d <= 12)
    # 18% at d=2 fading linearly to 0 at d=12
    fall = 1.0 - (d[band] - 2) / 10.0
    factor[band] = 1.0 - 0.18 * fall
    # floor-join AO: 12px band below the railing line, floor only (not mask)
    RAIL_Y = int(H * 0.762)
    rows = np.arange(H)[:, None]
    below = (rows >= RAIL_Y) & (rows < RAIL_Y + 12)
    fj = below & (~mask)
    fall2 = np.broadcast_to(1.0 - (rows - RAIL_Y) / 12.0, (H, W))
    factor[fj] = np.minimum(factor[fj], 1.0 - 0.18 * fall2[fj])
    return factor

def haze_shafts_alpha(H, W):
    """Two parallel-slanting shafts (07 rule: same slant per shot).
    Returns list of (alpha_map, colour_rgb01)."""
    def shaft(top_x0, top_x1, bot_x0, bot_x1):
        layer = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(layer)
        d.polygon([(top_x0, 0), (top_x1, 0), (bot_x1, H), (bot_x0, H)], fill=255)
        layer = layer.filter(ImageFilter.GaussianBlur(18))
        a = np.array(layer).astype(np.float32) / 255.0
        grad = np.clip(1.0 - np.arange(H)[:, None] / H, 0, 1) ** 1.5  # brighter at source
        return a * grad
    cyan = np.array([0.0, 200 / 255.0, 1.0], dtype=np.float32)
    pink = np.array([1.0, 64 / 255.0, 180 / 255.0], dtype=np.float32)
    # dominant cyan shaft top-right, faint pink shaft top-left; both slant right
    s1 = shaft(int(W * 0.78), int(W * 0.83), int(W * 0.88), int(W * 0.93))
    s2 = shaft(int(W * 0.12), int(W * 0.17), int(W * 0.22), int(W * 0.27))
    return [(s1, cyan, 0.28), (s2, pink, 0.12)]

def base_frame(orig_rgb, lut, size, shafts):
    """Shared base: grade -> LUT -> AO -> pink sky -> bloom -> haze -> skin-protect.
    Returns (base_float01, mask_cut, mask_full, info_dict). mask_cut is
    rim-only (railing cut); mask_full is the true silhouette for every
    stencil (AO / sky / shafts) so no fake rectangle is drawn."""
    H, W, _ = orig_rgb.shape
    orig = orig_rgb.astype(np.float32) / 255.0
    arr = np.clip(orig * np.array([0.85, 0.95, 1.2], dtype=np.float32), 0, 1)
    arr = apply_lut_chunked((np.clip(arr, 0, 1) * 255).astype(np.uint8), lut, size).astype(np.float32) / 255.0
    mask, mask_full, minfo = build_character_mask(orig_rgb)
    if mask is None:
        raise RuntimeError(f"mask failed: {minfo}")
    # AO multiply (own layer, constant) — full silhouette, so no rectangle
    arr = arr * ao_layer(mask_full, H, W)[..., None]
    # pink sky — steady practical
    pink = np.array([1.0, 64 / 255.0, 180 / 255.0], dtype=np.float32)
    sky_h = int(H * 0.45)
    ramp = np.clip(1.0 - np.arange(H)[:, None] / sky_h, 0, 1) ** 1.2
    ramp = np.where(np.arange(H)[:, None] < sky_h, ramp, 0)
    a = ramp * 0.45 * (~mask_full)[..., None].astype(np.float32)
    arr = arr * (1 - a) + screen(arr, np.tile(pink, (H, W, 1))) * a
    # bloom: brights only, cyan hue-keyed + hot core
    bright = np.clip((arr - 0.72) / 0.28, 0, 1)
    bloom = ndimage.gaussian_filter(bright, 6)
    cyan = np.array([0.0, 200 / 255.0, 1.0], dtype=np.float32)
    arr = np.clip(arr + bloom * cyan[None, None, :] * 0.35, 0, 1)
    hot = np.clip((arr - 0.88) / 0.12, 0, 1)
    hotb = ndimage.gaussian_filter(hot, 14)
    arr = np.clip(arr + hotb * 0.20, 0, 1)
    # haze shafts, interrupted by the character mask
    for alpha, colour, strength in shafts:
        sa = alpha * strength * (~mask_full).astype(np.float32)
        arr = arr * (1 - sa[..., None]) + screen(arr, np.tile(colour, (H, W, 1))) * sa[..., None]
    # haze veil: faint blue-violet, stronger at top
    veil = (np.clip(1.0 - np.arange(H)[:, None] / H, 0, 1) ** 2 * 0.05)[..., None]
    arr = np.clip(arr + np.array([0.08, 0.06, 0.16], dtype=np.float32) * veil, 0, 1)
    # skin-protect: skin pixels' blue 30% back toward original (mauve fix)
    r, g, b = orig_rgb.astype(np.float32)[..., 0], orig_rgb.astype(np.float32)[..., 1], orig_rgb.astype(np.float32)[..., 2]
    skin = (r > b + 25) & (r > 60) & (r < 190) & (g > 35) & (g < 150)
    arr[..., 2] = np.where(skin, arr[..., 2] * 0.7 + (orig[..., 2]) * 0.3, arr[..., 2])
    # skin patch measurement (same patch as Level 3: y 250:290, x 520:560)
    def skin_mean(x):
        return x[250:290, 520:560].reshape(-1, 3).mean(axis=0) * 255
    sb, sa = skin_mean(orig), skin_mean(arr)
    info = {"mask": minfo,
            "skin_before": [round(float(v), 1) for v in sb],
            "skin_after": [round(float(v), 1) for v in sa]}
    return arr, mask, mask_full, info

def rim(arr, mask, inner_rgb, outer_rgb, gain=0.9, cut=None):
    dil2 = ndimage.binary_dilation(mask, iterations=2)
    dil5 = ndimage.binary_dilation(mask, iterations=5)
    inner = dil2 & ~mask; outer = dil5 & ~dil2
    if cut is not None:
        # Suppress rim on the mask builder's artificial railing cut: the
        # horizontal step at RAIL_Y outside the boot band is never silhouette,
        # and the vertical boot-band sides are fake when the cut truncated a
        # wider body below the line (close-up frames). A 9px gap in real rim
        # at that height is invisible; a fake rectangle across the frame is not.
        H, W = mask.shape
        ys = np.arange(H)[:, None]; xs = np.arange(W)[None, :]
        ry, bx0, bx1 = cut["rail_y"], cut["bx0"], cut["bx1"]
        horiz = (np.abs(ys - ry) <= 4) & ((xs < bx0) | (xs > bx1))
        inner[horiz] = False; outer[horiz] = False
        if cut["truncated"]:
            vert = (ys >= ry) & ((np.abs(xs - bx0) <= 4) | (np.abs(xs - bx1) <= 4))
            inner[vert] = False; outer[vert] = False
    inner_c = np.array(inner_rgb, dtype=np.float32) / 255.0
    outer_c = np.array(outer_rgb, dtype=np.float32) / 255.0
    out = np.clip(arr + inner_c * inner[..., None].astype(np.float32) * gain, 0, 1)
    out = np.clip(out + outer_c * outer[..., None].astype(np.float32) * gain, 0, 1)
    return out

def to_u8(arr):
    return (np.clip(arr, 0, 1) * 255).astype(np.uint8)
