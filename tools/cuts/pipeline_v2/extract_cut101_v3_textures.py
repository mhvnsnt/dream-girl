#!/usr/bin/env python3
"""Extract official-sheet textures for CUT 101 v3 (identity reference, not a sliding cutout)."""
from __future__ import annotations

from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageDraw

REPO = Path(__file__).resolve().parents[3]
SHEET = REPO / "designs" / "media-generation-quezada-character-sheet-v1-0-2cb9ada8-eafd-4ffe-928b-39df2d2a9249.webp"
CUTOUT = REPO / "designs" / "cutout-quezada.png"

# Tight boxes inside the head-study frames (1920x1280 sheet).
FRONT_BOX = (1406, 82, 1870, 494)
PROFILE_BOX = (1406, 562, 1870, 952)
# Shirt graphic on the official cutout (496x1240).
GRAPHIC_BOX = (155, 330, 345, 560)
# Pointing hand (his right / viewer's left) on the cutout.
HAND_BOX = (20, 8, 120, 120)


def _flood_white(im: Image.Image, thresh: int = 248) -> Image.Image:
    """Make the study's pink/paper background transparent; keep interior whites (sclera, metal)."""
    rgba = im.convert("RGBA")
    a = np.array(rgba)
    rgb, al = a[:, :, :3], a[:, :, 3]
    pink = np.array([254, 195, 208], dtype=np.int16)
    dist_pink = np.abs(rgb.astype(np.int16) - pink).sum(axis=2)
    white = (rgb.min(axis=2) >= thresh) & (rgb.max(axis=2) - rgb.min(axis=2) < 14)
    # pale pink paper (sheet bg) or leftover white mat
    paper = (dist_pink < 90) | white
    h, w = paper.shape
    # flood from the border only
    vis = np.zeros((h, w), dtype=bool)
    stack = []
    for x in range(w):
        if paper[0, x]:
            stack.append((0, x))
        if paper[h - 1, x]:
            stack.append((h - 1, x))
    for y in range(h):
        if paper[y, 0]:
            stack.append((y, 0))
        if paper[y, w - 1]:
            stack.append((y, w - 1))
    while stack:
        y, x = stack.pop()
        if vis[y, x] or not paper[y, x]:
            continue
        vis[y, x] = True
        if y > 0:
            stack.append((y - 1, x))
        if y + 1 < h:
            stack.append((y + 1, x))
        if x > 0:
            stack.append((y, x - 1))
        if x + 1 < w:
            stack.append((y, x + 1))
    # slight dilate to eat the paper fringe around dreads
    ker = np.ones((3, 3), dtype=bool)
    pad = np.pad(vis, 1, constant_values=False)
    dil = np.zeros_like(vis)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            dil |= pad[1 + dy : h + 1 + dy, 1 + dx : w + 1 + dx]
    a[:, :, 3] = np.where(dil, 0, al)
    return Image.fromarray(a)


def _despill_cutout(im: Image.Image) -> Image.Image:
    a = np.array(im.convert("RGBA"))
    rgb = a[:, :, :3].astype(np.int16)
    al = a[:, :, 3]
    pink = np.array([254, 195, 208], dtype=np.int16)
    dist = np.abs(rgb - pink).sum(axis=2)
    trans = al < 40
    pad = np.pad(trans, 1, constant_values=False)
    edge = np.zeros_like(trans)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            edge |= pad[1 + dy : trans.shape[0] + 1 + dy, 1 + dx : trans.shape[1] + 1 + dx]
    halo = (dist < 70) & edge & (al > 0)
    a[:, :, 3] = np.where(halo, 0, al)
    return Image.fromarray(a)


def extract_blue_stand(sheet: Image.Image) -> Image.Image:
    # Tight on the blue guardian; the old 560 right edge caught Quezada's sleeve.
    crop = sheet.convert("RGBA").crop((40, 130, 500, 1120))
    a = np.array(crop)
    rgb = a[:, :, :3].astype(np.int16)
    paper = (np.abs(rgb - np.array([254, 195, 208])).sum(axis=2) < 90) | (
        (rgb.min(axis=2) > 240) & ((rgb.max(axis=2) - rgb.min(axis=2)) < 18)
    )
    b, g, r = a[:, :, 2], a[:, :, 1], a[:, :, 0]
    bluish = (b.astype(int) > r.astype(int) + 8) & (b.astype(int) > 50)
    ink = (rgb.max(axis=2) < 70) & (b.astype(int) >= r.astype(int) - 5)
    keep = (bluish | ink) & ~paper
    # drop a right-edge strip that still looks like warm cloth / skin
    xs = np.arange(a.shape[1])
    warm = (r.astype(int) > b.astype(int) + 15) & (r.astype(int) > 60)
    keep &= ~warm
    a[:, :, 3] = np.where(keep, 255, 0).astype(np.uint8)
    # drop tiny specks
    try:
        from scipy import ndimage
        lab, n = ndimage.label(a[:, :, 3] > 0)
        sizes = ndimage.sum(a[:, :, 3] > 0, lab, index=range(1, n + 1))
        keep_l = np.zeros(n + 1, dtype=bool)
        keep_l[1:] = np.array(sizes) >= 80
        a[:, :, 3] = np.where(keep_l[lab], a[:, :, 3], 0)
    except Exception:
        pass
    im = Image.fromarray(a)
    bbox = im.getbbox()
    if bbox:
        x0, y0, x1, y1 = bbox
        padn = 16
        im = im.crop((max(0, x0 - padn), max(0, y0 - padn), min(im.size[0], x1 + padn), min(im.size[1], y1 + padn)))
    return im


def extract_frown_variant(front: Image.Image) -> Image.Image:
    """Slight frown: nudge the existing mouth ink down at the corners. No new strokes."""
    out = front.copy()
    a = np.array(out)
    h, w = a.shape[:2]
    # mouth is in the lower third of the face, middle of the card
    # shift a small band at the mouth corners downward 2px (existing pixels only)
    y0, y1 = int(h * 0.58), int(h * 0.72)
    x0, x1 = int(w * 0.32), int(w * 0.68)
    band = a[y0:y1, x0:x1].copy()
    shifted = np.zeros_like(band)
    # corners move down 2px, center stays; linear
    bw = band.shape[1]
    for x in range(bw):
        t = abs((x / max(1, bw - 1)) - 0.5) * 2  # 0 at center, 1 at edges
        dy = int(round(2 * t))
        if dy:
            shifted[dy:, x] = band[:-dy, x]
            shifted[:dy, x] = band[:dy, x]
        else:
            shifted[:, x] = band[:, x]
    a[y0:y1, x0:x1] = shifted
    return Image.fromarray(a)


def write_textures(dest: Path) -> dict:
    dest.mkdir(parents=True, exist_ok=True)
    sheet = Image.open(SHEET)
    cut = _despill_cutout(Image.open(CUTOUT))

    front = _flood_white(sheet.crop(FRONT_BOX))
    profile = _flood_white(sheet.crop(PROFILE_BOX))
    # trim to content
    for name, im in (("face_front.png", front), ("face_profile.png", profile)):
        bb = im.getbbox()
        if bb:
            im = im.crop(bb)
        im.save(dest / name)
        if name == "face_front.png":
            extract_frown_variant(im).save(dest / "face_front_frown.png")
            front = im

    graphic = cut.crop(GRAPHIC_BOX)
    graphic.save(dest / "shirt_graphic.png")

    hand = cut.crop(HAND_BOX)
    hand.save(dest / "point_hand.png")

    # official full cutout, despilled, for reference / leftover decals
    cut.save(dest / "cutout_quezada.png")
    # head from the cutout (includes the on-model 3/4-ish front used in the body drawing)
    head = cut.crop((40, 0, 460, 280))
    bb = head.getbbox()
    if bb:
        head = head.crop(bb)
    head.save(dest / "head_cutout.png")

    stand = extract_blue_stand(sheet)
    stand.save(dest / "stand_blue.png")

    # skin sample from the forearm
    skin = cut.crop((70, 250, 110, 320))
    arr = np.array(skin)
    m = arr[:, :, 3] > 200
    if m.any():
        mean = arr[:, :, :3][m].mean(axis=0)
    else:
        mean = np.array([220, 200, 185])
    Image.new("RGB", (16, 16), tuple(int(c) for c in mean)).save(dest / "skin_swatch.png")
    (dest / "skin_rgb.txt").write_text(",".join(str(int(c)) for c in mean) + "\n")

    # pants swatch
    pants = cut.crop((180, 700, 280, 850))
    pants.save(dest / "pants_swatch.png")

    info = {p.name: p.stat().st_size for p in dest.glob("*")}
    print("textures", dest, info)
    return info


if __name__ == "__main__":
    import sys
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/cut101_v3_tex")
    write_textures(dest)
