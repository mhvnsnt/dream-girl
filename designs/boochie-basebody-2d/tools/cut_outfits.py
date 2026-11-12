#!/usr/bin/env python3
"""Boochie outfit-sheet cutter — stage 1: detect panels + figure mask, debug overlay.
Stage 2 (cutting) runs only after the bands are verified own-eyes.
Usage: python3 cut_outfits.py --stage 1
"""
import argparse, json, os
import cv2
import numpy as np
from PIL import Image

WORK = "/home/hatch/workspace/_cast-basebodies-20261112/boochie-2d"
SHEETS = {
    "relaxed": "sheets/media-generation-boochie-outfit-relaxed-home-v1-0-36d6eb97-34c5-48f7-90e3-cec3c163e81b.webp",
    "swim": "sheets/media-generation-boochie-outfit-swimwear-v1-0-af6fea95-32a2-4291-9856-8be3760a3b48.webp",
}
PINK = np.array([255, 195, 202], dtype=np.float32)  # sheet background

def load(name):
    p = os.path.join(WORK, SHEETS[name])
    im = cv2.imread(p)
    return cv2.cvtColor(im, cv2.COLOR_BGR2RGB)

def find_frames(rgb):
    """Black frame rectangles: threshold near-black, find contours, keep big rects."""
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    _, bw = cv2.threshold(gray, 60, 255, cv2.THRESH_BINARY_INV)
    cnts, _ = cv2.findContours(bw, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    rects = []
    for c in cnts:
        x, y, w, h = cv2.boundingRect(c)
        if w > 150 and h > 150:
            rects.append((x, y, w, h))
    rects.sort(key=lambda r: (r[0], r[1]))
    return rects

def figure_mask(rgb, rect):
    """Inside a panel rect, pink background -> 0, everything else -> figure."""
    x, y, w, h = rect
    panel = rgb[y:y + h, x:x + w].astype(np.float32)
    dist = np.sqrt(((panel - PINK) ** 2).sum(axis=2))
    # pink bg is close to PINK; line art / skin / fabric are far. Also pure-white
    # paper inside panels (labels) is far from pink -> excluded by flood-fill below.
    bg = dist < 60
    # flood-fill background from INSIDE the frame border (inset 6px), all around
    bg_u8 = np.where(bg, 255, 0).astype(np.uint8)
    ff = bg_u8.copy()
    mask = np.zeros((h + 2, w + 2), np.uint8)
    seeds = []
    for sx in range(6, w - 6, 20):
        seeds += [(sx, 6), (sx, h - 7)]
    for sy in range(6, h - 6, 20):
        seeds += [(6, sy), (w - 7, sy)]
    for sx, sy in seeds:
        if ff[sy, sx]:
            cv2.floodFill(ff, mask, (sx, sy), 128)
    bg2 = ff == 128
    fig = ~bg2
    # zero the frame ring itself (black border is not figure)
    fig[:8, :] = False
    fig[-8:, :] = False
    fig[:, :8] = False
    fig[:, -8:] = False
    # zero the label box (top-left) and the caption strip (bottom) — they are
    # sheet furniture, not figure
    fig[:95, :170] = False
    fig[-48:, :] = False
    # keep the largest component = the person, PLUS any other component >= 400px
    # whose centroid lies within the person's bbox expanded by 60px (detached
    # feet/slides can separate from the body through thin line-art gaps)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(fig.astype(np.uint8), 8)
    keep = np.zeros_like(fig)
    if n > 1:
        biggest = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        keep[lab == biggest] = True
        ys, xs = np.where(keep)
        x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
        for i in range(1, n):
            if i == biggest or stats[i, cv2.CC_STAT_AREA] < 400:
                continue
            cx = stats[i, cv2.CC_STAT_LEFT] + stats[i, cv2.CC_STAT_WIDTH] // 2
            cy = stats[i, cv2.CC_STAT_TOP] + stats[i, cv2.CC_STAT_HEIGHT] // 2
            if x0 - 60 <= cx <= x1 + 60 and y0 - 60 <= cy <= y1 + 60:
                keep[lab == i] = True
    return keep

def skin_mask_kmeans(rgb, fig):
    """Data-driven skin: k-means on figure pixels; skin cluster(s) are the tan
    family (R clearly above B, mid luminance). Returns boolean skin mask."""
    ys, xs = np.where(fig)
    if len(xs) < 1000:
        return np.zeros(fig.shape, bool)
    px = rgb[ys, xs].astype(np.float32)
    # subsample for speed
    if len(px) > 60000:
        idx = np.random.RandomState(0).choice(len(px), 60000, replace=False)
        px = px[idx]
    _, labels, centers = cv2.kmeans(px, 7, None,
                                    (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 1.0),
                                    3, cv2.KMEANS_PP_CENTERS)
    skin_centers = []
    for c in centers:
        r, g, b = c
        lum = (r + g + b) / 3
        if 150 < r < 250 and 110 < g < 225 and (r - b) > 18 and (r - g) > 6 and 120 < lum < 235:
            skin_centers.append(c)
    if not skin_centers:
        return np.zeros(fig.shape, bool)
    full = rgb.astype(np.float32)
    dists = [np.sqrt(((full - c) ** 2).sum(axis=2)) for c in skin_centers]
    dmin = np.minimum.reduce(dists)
    return (dmin < 45) & fig


def skin_mask(rgb):
    """Legacy single-image skin rule (kept for reference; stage 2 uses k-means)."""
    r = rgb[:, :, 0].astype(np.int16)
    g = rgb[:, :, 1].astype(np.int16)
    b = rgb[:, :, 2].astype(np.int16)
    return (r > 140) & ((r - b) > 35) & ((r - g) > 12) & ((r - g) < 95) & (g > 85)

def cut_piece(rgb, fig, bbox, yfrac, name, mode, skin=None):
    """Cut one garment from the person bbox. mode: 'nonskin' | 'dark'.
    skin: boolean skin mask (k-means); if None, computed with legacy rule.
    Returns (rgba PIL image, info dict)."""
    x0, y0, x1, y1 = bbox
    h = y1 - y0
    ya, yb = y0 + int(h * yfrac[0]), y0 + int(h * yfrac[1])
    band = np.zeros_like(fig)
    band[ya:yb, x0:x1 + 1] = True
    work = fig & band
    if skin is None:
        skin = skin_mask(rgb)
    if mode == "nonskin":
        sel = work & ~skin
    else:  # dark
        lum = rgb.astype(np.float32).mean(axis=2)
        sel = work & (lum < 105)
    # close small gaps, fill enclosed holes (print whites / drawstrings inside)
    sel_u8 = sel.astype(np.uint8)
    sel_u8 = cv2.morphologyEx(sel_u8, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8), iterations=2)
    from scipy import ndimage as ndi
    sel = ndi.binary_fill_holes(sel_u8 > 0)
    # dark-fraction row trims (garment edges are where dark rows span the width).
    if mode == "nonskin" and not name.startswith("SLIDE"):
        lum = rgb.astype(np.float32).mean(axis=2)
        dark = (lum < 105) & sel
        rows = np.where(sel.any(axis=1))[0]
        if len(rows):
            frac = np.array([dark[r].sum() / max(sel[r].sum(), 1) for r in rows])
            if "TEE" in name:
                # tee ends just above the solid-dark shorts waistband: scan
                # bottom-up for 3 consecutive rows with dark frac > 0.75
                cut = None
                for i in range(len(rows) - 3, max(0, len(rows) // 2), -1):
                    if (frac[i:i + 3] > 0.75).all():
                        cut = rows[i]
                        break
                if cut is not None:
                    sel[cut:, :] = False
            else:  # SHORTS / TRUNKS: first/last row with dark frac > 0.45 (top),
                # and width-drop for the hem (bottom): shorts rows span the full
                # hip width; leg rows below the hem are narrow columns, even
                # though their hatch shading is dark enough to fool dark-frac.
                wide = rows[frac > 0.45]
                if len(wide):
                    sel[:wide[0], :] = False
                if "TRUNKS" in name:
                    # trunks legs are wide thighs (width-drop fails); but the
                    # solid-black pattern ends at the hem while thigh hatch is
                    # lighter — strict lum<75 dark-frac finds the hem.
                    dark75 = (lum < 75) & sel
                    frac75 = np.array([dark75[r].sum() / max(sel[r].sum(), 1) for r in rows])
                    wide75 = rows[frac75 > 0.45]
                    if len(wide75):
                        sel[wide75[-1] + 1:, :] = False
                else:
                    widths = sel.sum(axis=1)
                    maxw = widths.max()
                    below = np.where(widths > 0.45 * maxw)[0]
                    if len(below):
                        sel[below[-1] + 1:, :] = False
    # keep largest component (garment body); slides keep all comps >= 300px
    n, lab, stats, _ = cv2.connectedComponentsWithStats(sel.astype(np.uint8), 8)
    if name.startswith("SLIDE"):
        keep = np.zeros_like(sel)
        for i in range(1, n):
            if stats[i, cv2.CC_STAT_AREA] >= 300:
                keep[lab == i] = True
        sel = keep
    elif n > 1:
        biggest = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        sel = lab == biggest
    # pink-fringe cleanup: drop pixels that are still sheet-pink (anti-aliased halo)
    pink_dist = np.sqrt(((rgb.astype(np.float32) - PINK) ** 2).sum(axis=2))
    sel = sel & (pink_dist > 45)
    ys, xs = np.where(sel)
    if len(xs) == 0:
        return None, None
    bx0, bx1, by0, by1 = int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())
    rgba = np.zeros((by1 - by0 + 1, bx1 - bx0 + 1, 4), dtype=np.uint8)
    rgba[:, :, :3] = rgb[by0:by1 + 1, bx0:bx1 + 1]
    rgba[:, :, 3] = np.where(sel[by0:by1 + 1, bx0:bx1 + 1], 255, 0).astype(np.uint8)
    info = {"name": name, "bbox_sheet": [bx0, by0, bx1, by1],
            "size": [bx1 - bx0 + 1, by1 - by0 + 1],
            "opaque_px": int(sel.sum()), "band_frac": list(yfrac), "mode": mode}
    return Image.fromarray(rgba, "RGBA"), info

def stage2():
    jobs = [
        ("relaxed", "FRONT", (60, 45, 478, 878), [
            ("BOOCHIE_RELAXED_TEE_FRONT", (0.20, 0.63), "nonskin"),
            ("BOOCHIE_RELAXED_SHORTS_FRONT", (0.60, 0.86), "nonskin"),
            ("BOOCHIE_RELAXED_SLIDES_FRONT", (0.90, 1.00), "dark"),
        ]),
        ("relaxed", "BACK", (562, 195, 448, 728), [
            ("BOOCHIE_RELAXED_TEE_BACK", (0.20, 0.63), "nonskin"),
            ("BOOCHIE_RELAXED_SHORTS_BACK", (0.60, 0.86), "nonskin"),
        ]),
        ("swim", "FRONT", (48, 46, 514, 1158), [
            ("BOOCHIE_SWIM_TRUNKS_FRONT", (0.40, 0.60), "nonskin"),
        ]),
        ("swim", "SIDE", (1351, 45, 521, 1158), [
            ("BOOCHIE_SWIM_TRUNKS_SIDE", (0.40, 0.60), "nonskin"),
        ]),
    ]
    manifest = {}
    for sheet, view, rect, garments in jobs:
        rgb = load(sheet)
        x, y, w, h = rect
        fig = figure_mask(rgb, rect)
        panel_rgb = rgb[y:y + h, x:x + w]
        skin = skin_mask_kmeans(panel_rgb, fig)
        print(f"[{sheet}/{view}] skin px: {int(skin.sum())} of figure {int(fig.sum())}")
        # figure bbox in SHEET coords
        sub = fig  # fig is already panel-local
        ys, xs = np.where(sub)
        bbox = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
        print(f"[{sheet}/{view}] person bbox panel-local: {bbox}")
        for gname, yfrac, mode in garments:
            # cut in panel-local coords, then translate info to sheet coords
            im, info = cut_piece(panel_rgb, sub, bbox, yfrac, gname, mode, skin=skin)
            if im is None:
                print(f"  {gname}: EMPTY — check bands")
                continue
            outdir = os.path.join(WORK, "clothing", sheet)
            os.makedirs(outdir, exist_ok=True)
            fn = f"{gname.lower()}-v4.png"
            out = os.path.join(outdir, fn)
            im.save(out)
            info["file"] = f"clothing/{sheet}/{fn}"
            info["bbox_sheet"] = [info["bbox_sheet"][0] + x, info["bbox_sheet"][1] + y,
                                  info["bbox_sheet"][2] + x, info["bbox_sheet"][3] + y]
            info["view"] = view
            info["source_sheet"] = SHEETS[sheet]
            import hashlib
            info["sha256"] = hashlib.sha256(open(out, "rb").read()).hexdigest()[:16]
            info["bytes"] = os.path.getsize(out)
            manifest[gname] = info
            print(f"  {gname}: {im.size} opaque={info['opaque_px']} -> {out}")
    json.dump(manifest, open(os.path.join(WORK, "clothing", "CLOTHING-MANIFEST.json"), "w"), indent=1)
    print(f"manifest: {len(manifest)} pieces")


def stage1():
    info = {}
    for name in SHEETS:
        rgb = load(name)
        rects = find_frames(rgb)
        print(f"[{name}] frames: {rects}")
        info[name] = {"size": list(rgb.shape[:2][::-1]), "frames": rects}
        # front panel = leftmost rect with h > 600
        front = [r for r in rects if r[3] > 600]
        front = min(front, key=lambda r: r[0]) if front else None
        print(f"[{name}] front panel: {front}")
        if front is None:
            continue
        fig = figure_mask(rgb, front)
        ys, xs = np.where(fig)
        print(f"[{name}] figure bbox in panel: x {xs.min()}-{xs.max()} y {ys.min()}-{ys.max()} "
              f"({xs.max()-xs.min()+1}x{ys.max()-ys.min()+1}) px={fig.sum()}")
        info[name]["front_panel"] = list(front)
        info[name]["figure_bbox_panel"] = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
        # debug overlay: panel + figure bbox + fractional band lines
        dbg = rgb.copy()
        x, y, w, h = front
        cv2.rectangle(dbg, (x, y), (x + w, y + h), (255, 0, 0), 3)
        fx0, fy0, fx1, fy1 = int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())
        cv2.rectangle(dbg, (x + fx0, y + fy0), (x + fx1, y + fy1), (0, 200, 0), 3)
        fh = fy1 - fy0
        for frac, col, lab in [(0.18, (255, 0, 0), "shoulders"), (0.42, (255, 128, 0), "waist"),
                               (0.58, (0, 0, 255), "hem/knee"), (0.86, (128, 0, 255), "ankle")]:
            yy = y + fy0 + int(fh * frac)
            cv2.line(dbg, (x, yy), (x + w, yy), col, 2)
            cv2.putText(dbg, lab, (x + 8, yy - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.7, col, 2)
        out = os.path.join(WORK, "assembly", f"boochie-cut-debug-{name}-v1.png")
        Image.fromarray(dbg).save(out)
        print(f"[{name}] debug -> {out}")
    json.dump(info, open(os.path.join(WORK, "assembly", "cut-frames.json"), "w"), indent=1)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", type=int, default=1)
    args = ap.parse_args()
    if args.stage == 2:
        stage2()
    else:
        stage1()


if __name__ == "__main__":
    main()
