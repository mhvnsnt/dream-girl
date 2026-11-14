#!/usr/bin/env python3
"""Satsuei stack proof v2 — CORRECTED (owner verdict 2026-11-14 ~15:01/15:02 CT).

v1 was REJECTED twice:
  (1) Wrong angle: the G1 book+arm key (downward 3/4) was pasted onto the
      Blender room render (a different angle). Even cut out, there is nowhere
      to place that key in that room that would make it right.
  (2) Unapproved 3D use (BUILD-!=USE gate): the Blender room is being BUILT,
      not approved for the episode. No compositing shots over the room, no 3D
      in any cut, until the owner explicitly approves that specific use.

v2 corrects both: the 2D key IS the shot. The background is DRAWN for the
key's own downward 3/4 angle (PIL wood desk, same palette and light direction
as the key) — the BG is drawn to match the key, never the other way around.
The Blender room is not in this proof at all (underlay/reference only).
ONE-CAMERA RULE (within a shot): every layer shares one camera/angle/light.
2D keys are NEVER cut out and pasted onto 3D backgrounds.

Stack (bottom -> top): drawn BG -> contact shadows -> key (1:1, natural
position — the key defines the shot) -> glow -> grade -> grain.
The key is G1 (closed pink diary + hand, 001R->002R transition, tr01_g1),
cut out of its own baked desk by color masks (see cut_key()). KNOWN PROOF
IMPERFECTION, documented not hidden: the cutout leaves a thin sliver of
G1's old desk at the frame's top edge (the desk wash passes the skin/sleeve
rules where it touches the fingertips). It is the same warm palette as the
drawn BG and sits at the frame edge; it does not float the key and does not
make a rectangle. In PRODUCTION no cutout is ever needed: keys are DRAWN on
separate layers (douga), so the key layer is clean by construction. This
cutout exists only to prove the shot construction from an existing baked
drawing.

Usage: python3 satsuei_stack_proof_v2.py [G1] [OUTDIR]
  G1:     the key drawing (default: the 001R->002R lane workdir copy of
          tr01_g1_tinted.png; lands in the repo under
          episodes/ep01/cut001r-002r/prod/transition/ when that branch lands)
  OUTDIR: where the proof + intermediates go (default: same dir as this script)
"""
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
import cv2

DEFAULT_G1 = ("/home/hatch/workspace/_cut001r-002r-production-20261114/"
              "work/final/tr01_g1_tinted.png")


def cut_key(a):
    """Cut the book+arm key out of G1. Returns (diary_hull, hand, key, alpha).

    Diary: pink|cream inside a bounding quad -> largest component -> fill ->
    convex hull (the diary is a convex quad; the hull also covers the page
    block and the white cover lines). Hand: skin|sleeve|sleeve-shade inside
    an arm polygon, split at y=130 — fingers get a light close only (the
    inter-finger gaps stay desk), wrist/sleeve get a heavy close + fill.
    """
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    H, W = R.shape
    pink = ((R > 170) & ((R - G) > 55) & ((R - B) > 20) & (G < 205)).astype(np.uint8)
    cream = ((R > 195) & (G > 175) & (B > 130) & ((R - B) < 95) & ((R - G) < 55)).astype(np.uint8)
    skin = ((R > 195) & ((R - G) > 15) & ((R - G) < 70) & ((R - B) > 35) & ((R - B) < 100) & (G > 140)).astype(np.uint8)
    sleeve = ((R > 190) & (G > 190) & (B > 185) & ((B - R) > -25) & ((R - G) < 25)).astype(np.uint8)
    sleeve_shade = ((B > R) & (B > G) & (R > 100) & (R < 215) & (B < 225)).astype(np.uint8)

    def poly_mask(poly):
        m = np.zeros((H, W), np.uint8)
        cv2.fillPoly(m, [np.array(poly, np.int32)], 1)
        return m

    def fill_holes(m):
        ff = m.copy()
        mask_ff = np.zeros((H + 2, W + 2), np.uint8)
        cv2.floodFill(ff, mask_ff, (0, 0), 2)
        return (np.where(ff == 2, 0, 1).astype(np.uint8) | m)

    diary_bound = poly_mask([(130, 80), (470, 25), (590, 440), (80, 405)])
    dc = ((pink | cream) & diary_bound).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(dc, 8)
    big = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    diary = fill_holes((lab == big).astype(np.uint8))
    rows, cols = np.where(diary > 0)
    pts = np.column_stack((cols, rows))
    hull = cv2.convexHull(pts)
    diary_hull = np.zeros((H, W), np.uint8)
    cv2.fillConvexPoly(diary_hull, hull, 1)

    arm_poly = [(420, 0), (580, 0), (720, 60), (896, 120), (896, 360),
                (650, 310), (590, 200), (530, 130), (450, 90)]
    raw = (((skin | sleeve | sleeve_shade) & poly_mask(arm_poly))).astype(np.uint8)
    top = raw.copy(); top[130:, :] = 0
    top = cv2.morphologyEx(top, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8), iterations=1)
    bot = raw.copy(); bot[:130, :] = 0
    bot = cv2.morphologyEx(bot, cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8), iterations=2)
    bot = fill_holes(bot)
    hand = (top | bot).astype(np.uint8)

    key = ((diary_hull | hand) > 0).astype(np.uint8)
    key_d = cv2.dilate(key, np.ones((7, 7), np.uint8), iterations=1)
    alpha = cv2.GaussianBlur(key_d.astype(np.float32), (0, 0), 2.0)
    return diary_hull, hand, key, np.clip(alpha * 255, 0, 255).astype(np.uint8)


def draw_bg(w, h, seed=7):
    """Draw the desk background FOR the key's downward 3/4 angle.

    Warm honey wood, horizontal grain (the key's desk grain runs
    horizontally at this angle), light wash from the upper-left — the same
    palette and light direction as G1's own desk, sampled from it:
    top-left (254,230,169), mid-left (254,214,118), deeper amber below.
    """
    rng = np.random.default_rng(seed)
    ys = np.linspace(0, 1, h)[:, None]
    xs = np.linspace(0, 1, w)[None, :]
    top = np.array([252, 222, 148], float)
    bot = np.array([206, 150, 80], float)
    base = top[None, None, :] * (1 - ys[..., None]) + bot[None, None, :] * ys[..., None]
    base = base + (np.array([12, 6, -6], float) * xs[..., None])  # warmer to the right
    # Light wash from the upper-left (same direction as the key's light).
    cy, cx = -60, 180
    d2 = ((np.arange(h)[:, None] - cy) ** 2 + (np.arange(w)[None, :] - cx) ** 2)
    wash = np.exp(-d2 / (2 * 520.0 ** 2))[..., None] * np.array([26, 20, 6], float)
    img = Image.fromarray(np.clip(base + wash, 0, 255).astype(np.uint8))
    # Grain: horizontal wavy lines, darker amber, varying alpha; a few light streaks.
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    for i in range(46):
        y0 = int(rng.uniform(0, h))
        ph = rng.uniform(0, 6.28)
        amp = rng.uniform(1.5, 4.0)
        per = rng.uniform(140, 320)
        pts = [(x, y0 + amp * np.sin(x / per * 6.28 + ph)) for x in range(0, w + 1, 16)]
        al = int(rng.uniform(28, 70))
        wd = int(rng.uniform(1, 3))
        dr.line(pts, fill=(168, 108, 52, al), width=wd)
    for i in range(9):
        y0 = int(rng.uniform(0, h))
        ph = rng.uniform(0, 6.28)
        pts = [(x, y0 + 3 * np.sin(x / 240.0 * 6.28 + ph)) for x in range(0, w + 1, 16)]
        dr.line(pts, fill=(242, 202, 132, int(rng.uniform(20, 40))), width=2)
    # Large soft mottling so the desk is not a flat gradient.
    for i in range(7):
        ex, ey = int(rng.uniform(0, w)), int(rng.uniform(0, h))
        erx, ery = int(rng.uniform(120, 320)), int(rng.uniform(40, 110))
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).ellipse([ex - erx, ey - ery, ex + erx, ey + ery], fill=int(rng.uniform(10, 26)))
        m = m.filter(ImageFilter.GaussianBlur(40))
        tone = np.array([238, 190, 120], float) if i % 2 else np.array([190, 130, 62], float)
        arr = np.asarray(img).astype(float)
        mf = (np.asarray(m).astype(float) / 255.0)[..., None]
        arr = arr * (1 - mf * 0.35) + tone[None, None, :] * (mf * 0.35)
        img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    img = Image.alpha_composite(img.convert("RGBA"), ov)
    # Vignette: darken the corners slightly.
    ygrid, xgrid = np.mgrid[0:h, 0:w]
    dist = np.sqrt(((xgrid - w / 2) / (w / 2)) ** 2 + ((ygrid - h / 2) / (h / 2)) ** 2)
    vig = np.clip((dist - 0.75) * 0.55, 0, 0.22)[..., None]
    arr = np.asarray(img.convert("RGB")).astype(float) * (1 - vig)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def contact_shadow(diary_hull, hand, w, h):
    """Contact shadows on the drawn desk. Light is upper-left, so shadows
    fall down-right. Darkest at contact, softening away; contact and cast
    are separate layers."""
    shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    # Cast shadow of the diary: hull shifted down-right, heavily blurred.
    M = np.float32([[1, 0, 10], [0, 1, 16]])
    shifted = cv2.warpAffine(diary_hull, M, (w, h))
    blur = cv2.GaussianBlur(shifted.astype(np.float32), (0, 0), 12)
    layer = np.zeros((h, w, 4), np.uint8)
    layer[..., 0], layer[..., 1], layer[..., 2] = 88, 52, 22
    layer[..., 3] = np.clip(blur * 255 * 0.50, 0, 255).astype(np.uint8)
    shadow = Image.alpha_composite(shadow, Image.fromarray(layer))
    # Contact line: the diary's bottom 8px band, lightly blurred, darker.
    bottom = diary_hull.copy()
    bottom[:-8, :] = 0
    bottom = diary_hull & np.vstack([np.zeros((8, w), np.uint8),
                                     np.ones((h - 8, w), np.uint8)])
    # bottom band = hull pixels whose y is within 8px of the hull's max y per column
    colmax = np.where(diary_hull > 0, np.arange(h)[:, None], -1).max(axis=0)
    yy = np.arange(h)[:, None]
    band = (diary_hull > 0) & (yy >= (colmax[None, :] - 8))
    band_blur = cv2.GaussianBlur(band.astype(np.float32), (0, 0), 3)
    layer2 = np.zeros((h, w, 4), np.uint8)
    layer2[..., 0], layer2[..., 1], layer2[..., 2] = 70, 40, 18
    layer2[..., 3] = np.clip(band_blur * 255 * 0.65, 0, 255).astype(np.uint8)
    shadow = Image.alpha_composite(shadow, Image.fromarray(layer2))
    # Soft shadow under the wrist/sleeve where it nears the desk.
    wrist = (hand > 0).astype(np.uint8)
    M2 = np.float32([[1, 0, 8], [0, 1, 12]])
    wshift = cv2.warpAffine(wrist, M2, (w, h))
    wblur = cv2.GaussianBlur(wshift.astype(np.float32), (0, 0), 10)
    layer3 = np.zeros((h, w, 4), np.uint8)
    layer3[..., 0], layer3[..., 1], layer3[..., 2] = 88, 52, 22
    layer3[..., 3] = np.clip(wblur * 255 * 0.28, 0, 255).astype(np.uint8)
    shadow = Image.alpha_composite(shadow, Image.fromarray(layer3))
    return shadow


def glow(img, radius=8, amount=0.25):
    arr = np.asarray(img).astype(np.float32)
    bright = np.clip((arr - 180) * 2.0, 0, 255)
    b = Image.fromarray(bright.astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius))
    barr = np.asarray(b).astype(np.float32)
    return Image.fromarray(np.clip(arr + barr * amount, 0, 255).astype(np.uint8))


def grade(img):
    img = ImageEnhance.Color(img).enhance(1.06)
    img = ImageEnhance.Brightness(img).enhance(1.02)
    arr = np.asarray(img).astype(np.float32)
    arr[:, :, 0] = np.clip(arr[:, :, 0] * 1.02 + 3, 0, 255)
    arr[:, :, 2] = np.clip(arr[:, :, 2] * 0.99, 0, 255)
    return Image.fromarray(arr.astype(np.uint8))


def grain(img, amount=6, seed=42):
    rng = np.random.default_rng(seed)
    arr = np.asarray(img).astype(np.float32)
    noise = rng.normal(0, amount, arr.shape[:2])[..., None]
    return Image.fromarray(np.clip(arr + noise, 0, 255).astype(np.uint8))


def main():
    g1_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_G1
    outdir = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__))
    os.makedirs(outdir, exist_ok=True)
    g1 = Image.open(g1_path).convert("RGB")
    w, h = g1.size
    a = np.asarray(g1).astype(int)
    print(f"KEY: {g1_path} {g1.size}")
    diary_hull, hand, key, alpha = cut_key(a)
    print(f"key px: {int(key.sum())} ({key.mean():.3f} of frame)")
    bg = draw_bg(w, h)
    bg.save(os.path.join(outdir, "bg_drawn_v2.png"))
    print(f"BG drawn: {bg.size} (wood desk, key's downward 3/4 angle)")
    comp = bg.convert("RGBA")
    comp = Image.alpha_composite(comp, contact_shadow(diary_hull, hand, w, h))
    key_rgba = np.zeros((h, w, 4), np.uint8)
    key_rgba[..., :3] = np.asarray(g1)
    key_rgba[..., 3] = alpha
    comp = Image.alpha_composite(comp, Image.fromarray(key_rgba))
    comp_rgb = comp.convert("RGB")
    comp_rgb.save(os.path.join(outdir, "composite_v2_nolook.png"))
    comp_rgb = grain(grade(glow(comp_rgb)))
    out = os.path.join(outdir, "satsuei_stack_proof_v2.png")
    comp_rgb.save(out)
    print(f"Wrote {out}: {comp_rgb.size} — stack BG(drawn) -> shadows -> key -> glow -> grade -> grain.")


if __name__ == "__main__":
    main()
