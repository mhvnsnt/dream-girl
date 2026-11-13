#!/usr/bin/env python3
"""Dream Girl nightlife Level 3 proof adapter — NOT a Cape Jones file.

Spec (from the audit / REPORT.md §5, fastest reuse path):
  Level 3, neon-alley-pink-cyan key, gold key + cyan dual rim, F-I2 numbers.
  F-I2 Night City Neon: night grade (0.85, 0.95, 1.2), cyan neon rim,
  city shafts, shadow dx -120, cyan hue-keyed glow.
  Dual-light rim V3 (DUAL-LIGHT-RIM-MIX-20261031.md, 15:53 mix):
  gold inner rim 0-2px (255,180,80) + cyan outer rim 2-5px (0,200,255).

What is borrowed, verbatim, and credited:
  parse_cube() + apply_lut_chunked() are copied from
  mhvnsnt/cape-jones main @ 395be72, cape-jones-rig/apply_compositor.py
  (the wired 16-layer compositor's LUT engine). The LUT applied here is
  PROVISIONAL/TEMPLATE per the M11 resolution (2026-11-12): the 30 looks
  are owner-approved, 0/30 .cube files are final. This frame is a
  provisional look-dev test, NOT a final grade.

What is adapted, and why (honest labels):
  - apply_compositor.py / apply_lighting_levels.py take a TRANSPARENT
    character plate (alpha = silhouette). A composited video frame has no
    alpha, so the rim + cast shadow need a character mask derived from the
    frame itself. The mask below is darkness + skin-tone in the central
    figure region, cleaned morphologically, largest component kept.
    If the mask fails its sanity checks it is SKIPPED and logged, never
    faked (same rule as apply_compositor.py's floor-gated wet reflection).
  - City shafts are the PIL gradient-fan placeholder (Screen ~20%).
    Per the audit §M6 / DUAL-LIGHT doc, the neon-alley key has NO
    established volumetric source and the PIL fan is DRAFT — labelled so.
  - The F-I2 night grade is applied to the whole composited frame here
    (in the Cape Jones stack the multiplier hits the background only,
    before the character is composited in). On a finished frame there is
    no separate background to grade, so whole-frame is the honest option.

Usage: python3 nightlife_level3.py PLATE.png LUT.cube OUTDIR
Writes: proof-after.png, proof-mask.png (mask debug), proof-log.txt
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

# --- LUT engine, copied verbatim from cape-jones apply_compositor.py ---
def parse_cube(path):
    size = None
    rows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("LUT_3D_SIZE"):
                size = int(line.split()[1])
                continue
            if line.startswith(("DOMAIN_", "TITLE", "LUT_1D", "LUT_3D")):
                continue
            parts = line.split()
            if len(parts) == 3:
                rows.append([float(x) for x in parts])
    if size is None or len(rows) != size ** 3:
        raise ValueError(f"bad .cube {path}: size={size} rows={len(rows)}")
    lut = np.array(rows, dtype=np.float32).reshape(size, size, size, 3)
    return lut, size


def apply_lut_chunked(img_rgb, lut, size):
    arr = img_rgb.astype(np.float32) / 255.0
    out = np.empty_like(arr)
    scale = size - 1
    for y0 in range(0, arr.shape[0], 128):
        chunk = arr[y0:y0 + 128]
        x = chunk * scale
        x0 = np.floor(x).astype(np.int32)
        x1 = np.minimum(x0 + 1, scale)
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
    """Dark-figure + skin-tone mask for a B&W-city + pink-sky frame.

    Valerie here: black hair/outfit (very dark) + dark-brown skin, against a
    light manga city (white/grey) and a pink sky. Mask = (dark pixels) OR
    (warm brown skin pixels), restricted to the central figure band,
    then binary closing + opening, largest component kept.
    Returns (mask_bool, debug_dict) or (None, reason).
    """
    arr = rgb.astype(np.float32)
    H, W, _ = arr.shape
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    dark = lum < 90
    # warm brown skin: R clearly > B, R in mid band, saturation present
    skin = (r > b + 25) & (r > 60) & (r < 190) & (g > 35) & (g < 150)
    m = dark | skin
    # restrict to central figure band: x 5%-95%, y 2%-98% (keep hair tips)
    band = np.zeros((H, W), dtype=bool)
    band[int(H * 0.02):int(H * 0.98), int(W * 0.05):int(W * 0.95)] = True
    m &= band
    m = ndimage.binary_closing(m, iterations=3)
    m = ndimage.binary_opening(m, iterations=2)
    m = ndimage.binary_fill_holes(m)
    lab, n = ndimage.label(m)
    if n == 0:
        return None, {"reason": "no components"}
    sizes = ndimage.sum_labels(np.ones_like(lab), lab, range(1, n + 1))
    k = int(np.argmax(sizes)) + 1
    m = lab == k
    m = ndimage.binary_closing(m, iterations=2)
    # RAILING FIX (run 1/2/3 defect): the rooftop railing joins the mask
    # through the boots. Run 2's wide body band and run 3's vertical
    # opening both failed — the railing is a fence (horizontal rail PLUS
    # vertical bars), so vertical structures survive an opening.
    # Correct fix: below the railing line, keep only the x-band the boots
    # themselves occupy where they cross the line (measured from the mask
    # row just above it, widest central run, +-12px). The railing outside
    # that band drops; inside it the boots occlude the railing anyway.
    RAIL_Y = int(H * 0.762)  # railing line on this plate (~975/1280)
    row = m[max(0, RAIL_Y - 2), :]
    xs_row = np.where(row)[0]
    if len(xs_row):
        # widest contiguous run in the central half of the row
        mid = (xs_row > W * 0.25) & (xs_row < W * 0.75)
        cand = xs_row[mid] if mid.any() else xs_row
        # find widest run among cand
        breaks = np.where(np.diff(cand) > 1)[0]
        starts = np.r_[0, breaks + 1]
        ends = np.r_[breaks, len(cand) - 1]
        k = int(np.argmax(ends - starts))
        bx0, bx1 = int(cand[starts[k]]) - 12, int(cand[ends[k]]) + 12
        keep = np.ones((H, W), dtype=bool)
        keep[RAIL_Y:, :] = False
        keep[RAIL_Y:, max(0, bx0):min(W, bx1 + 1)] = True
        m &= keep
    cov = float(m.mean())
    ys, xs = np.where(m)
    info = {"coverage": cov, "bbox": (int(xs.min()), int(ys.min()),
                                      int(xs.max()), int(ys.max())),
            "components": int(n)}
    if not (0.03 < cov < 0.65):
        return None, {"reason": f"coverage {cov:.3f} outside 0.03-0.65", **info}
    return m, info


def main():
    plate_path, lut_path, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(outdir, exist_ok=True)
    log = []
    im = Image.open(plate_path).convert("RGB")
    W, H = im.size
    arr = np.array(im).astype(np.float32) / 255.0
    orig = arr.copy()

    # 1. F-I2 night grade (0.85, 0.95, 1.2) — whole composited frame (see header).
    grade = np.array([0.85, 0.95, 1.2], dtype=np.float32)
    arr = np.clip(arr * grade, 0, 1)
    log.append(f"F-I2 night grade multiplier (0.85,0.95,1.2) applied whole-frame")

    # 2. PROVISIONAL LUT-12 33^3 (lut-33-neon-alley-pink-cyan.cube), trilinear.
    lut, size = parse_cube(lut_path)
    arr = apply_lut_chunked((np.clip(arr, 0, 1) * 255).astype(np.uint8),
                            lut, size).astype(np.float32) / 255.0
    log.append(f"PROVISIONAL LUT {os.path.basename(lut_path)} size {size} trilinear (template, NOT final)")

    # Mask first: the pink-sky and rim passes both need it.
    mask, minfo = build_character_mask((orig * 255).astype(np.uint8))
    if mask is None:
        log.append(f"character mask FAILED: {minfo} — rim/shadow/pink-sky-protect skipped")
    else:
        log.append(f"character mask OK: coverage {minfo['coverage']:.3f} bbox {minfo['bbox']}")
        Image.fromarray((mask * 255).astype(np.uint8)).save(os.path.join(outdir, "proof-mask.png"))

    # 2b. PINK SKY (Dream Girl adaptation, run-2 fix): the LUT + F-I2 grade
    # together kill the pink — the house pair (hot pink + cyan) vanishes.
    # Restore hot-pink neon sky light on the SKY ONLY (top 45%, vertical
    # falloff, character mask excluded), Screen, so the pink reads as sky
    # light, never as a tint on her. Night stays night.
    if mask is not None:
        pink = np.array([1.0, 64 / 255.0, 180 / 255.0], dtype=np.float32)
        sky_h = int(H * 0.45)
        ramp = np.clip(1.0 - np.arange(H)[:, None] / sky_h, 0, 1) ** 1.2
        ramp = np.where(np.arange(H)[:, None] < sky_h, ramp, 0)
        a = ramp * 0.45 * (~mask)[..., None].astype(np.float32)
        arr = arr * (1 - a) + screen(arr, np.tile(pink, (H, W, 1))) * a
        log.append("pink sky: hot pink (255,64,180) Screen 0.45 top-45% falloff, character excluded")

    # 3. Bloom/glow: brights only, cyan hue-keyed (F-I2 cyan hue-keyed glow).
    bright = np.clip((arr - 0.72) / 0.28, 0, 1)
    bloom = ndimage.gaussian_filter(bright, 6)
    cyan = np.array([0.0, 200 / 255.0, 1.0], dtype=np.float32)
    # tint the bloom toward cyan, add low
    bloom_tinted = bloom * cyan[None, None, :]
    arr = np.clip(arr + bloom_tinted * 0.35, 0, 1)
    log.append("bloom/glow: brights-only blur, cyan hue-keyed, Add 0.35")

    # 4. City shafts: PIL gradient fan, Screen ~20% — DRAFT (see header, M6).
    ray_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ray_layer)
    for (top_x, bottom_x) in [(int(W * 0.12), int(W * 0.22)), (int(W * 0.78), int(W * 0.88))]:
        d.polygon([(top_x, 0), (top_x + 50, 0), (bottom_x + 110, H), (bottom_x - 50, H)],
                  fill=(0, 200, 255, 255))
    ray_layer = ray_layer.filter(ImageFilter.GaussianBlur(12))
    ra = np.array(ray_layer).astype(np.float32)
    grad = np.clip(1.0 - np.arange(H)[:, None] / H, 0, 1) ** 1.5
    ra_a = (ra[:, :, 3] / 255.0) * grad * 0.20
    arr = arr * (1 - ra_a[..., None]) + screen(arr, np.tile(cyan, (H, W, 1))) * ra_a[..., None]
    log.append("city shafts: PIL gradient fan Screen 0.20 cyan — DRAFT placeholder (M6: no volumetric source for neon-alley key)")

    # 5. V3 double rim + F-I2 cast shadow dx -120 (mask already built above).
    mask_img = Image.new("L", (W, H), 0)
    if mask is None:
        log.append("RIM+SHADOW SKIPPED: no character mask (see mask failure above)")
    else:
        # V3: gold inner 0-2px + cyan outer 2-5px, Add.
        dil2 = ndimage.binary_dilation(mask, iterations=2)
        dil5 = ndimage.binary_dilation(mask, iterations=5)
        inner = dil2 & ~mask
        outer = dil5 & ~dil2
        gold = np.array([1.0, 180 / 255.0, 80 / 255.0], dtype=np.float32)
        arr = np.clip(arr + gold * inner[..., None].astype(np.float32) * 0.9, 0, 1)
        arr = np.clip(arr + cyan * outer[..., None].astype(np.float32) * 0.9, 0, 1)
        log.append("rim V3: gold inner 0-2px (255,180,80) + cyan outer 2-5px (0,200,255), Add 0.9")
        # F-I2 cast shadow: DROPPED (run-2 verdict). The flattened shadow
        # reads as a grey smear on this rooftop — there is no floor plane
        # for it (rooftop edge + railing, not a studio floor). Skipped and
        # logged, not faked; the dx -120 number stays in the spec for
        # plates that do have a floor.
        log.append("cast shadow SKIPPED: no floor plane on this rooftop plate (run-2 smear); F-I2 dx -120 kept in spec for floor plates")

    out = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGB")
    out.save(os.path.join(outdir, "proof-after.png"))
    # skin-tone check: sample a face/skin patch (fixed box on this plate)
    # face approx x 560-660, y 300-380 in the 1280 frame — measured from probe-01.
    def skin_mean(a):
        patch = a[250:290, 520:560]  # densest 40x40 skin block, measured 2026-11-12
        return patch.reshape(-1, 3).mean(axis=0) * 255
    sb = skin_mean(orig)
    sa = skin_mean(arr)
    log.append(f"skin patch mean BEFORE rgb=({sb[0]:.0f},{sb[1]:.0f},{sb[2]:.0f}) AFTER rgb=({sa[0]:.0f},{sa[1]:.0f},{sa[2]:.0f})")
    with open(os.path.join(outdir, "proof-log.txt"), "w") as f:
        f.write("\n".join(log) + "\n")
    print("\n".join(log))


if __name__ == "__main__":
    main()
