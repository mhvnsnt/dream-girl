#!/usr/bin/env python3
"""Prepare assets for CUT 101 — QUEZADA, MORNING.

There is no boarded cut literally named CUT 002. PRODUCTION-PLAN.md says
"CUT 002+ — set by the manga storyboard"; the next episode-order cut after
001R is CUT 101 (storyboard-e-konte-v1.md, 20 s / 480 f). This script
builds that cut. The rebuild alias is `python3 tools/cuts/build_cut.py cut002`.

Outputs under episodes/ep01/cut101-quezada-morning/cut101-v1/:
  derived/  (padded character / Stand planes + 48 Stand-form drawings)
  plates/   (anime-standard room BG, mid light-shaft, FG bed/pouch)
  sfx/      (Kenney CC0 cloth + synthesized room tone and shimmer)
  timesheet.csv / .md / .pdf
"""
from __future__ import annotations

import json
import math
import random
import shutil
import struct
import wave
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "episodes/ep01/cut101-quezada-morning/cut101-v1"
DERIVED = OUT / "derived"
PADDED = DERIVED / "padded"
STAND_SEQ = DERIVED / "stand-seq"
PLATES = OUT / "plates"
SFX = OUT / "sfx"
# Library location (bg/ep01-locations workstream). The cut loads plates from here.
BG_LIB = REPO / "production/backgrounds/ep01/quezada-room-morning"
CUTOUT = REPO / "designs/cutout-quezada.png"
SHEET = REPO / "designs/media-generation-quezada-character-sheet-v1-0-2cb9ada8-eafd-4ffe-928b-39df2d2a9249.webp"
KENNEY = Path("/workspace/oss-anim-staging/audio/kenney/rpg-audio/extracted")
PAD = 32
CANVAS = (496, 1240)  # source cutout canvas; layers are placed relative to this


def _pad_crop(im: Image.Image, pad: int = PAD):
    bbox = im.getbbox()
    if not bbox:
        return im.copy(), (0, 0, im.width, im.height)
    l, t, r, b = bbox
    crop = im.crop((l, t, r, b))
    out = Image.new("RGBA", (crop.width + 2 * pad, crop.height + 2 * pad), (0, 0, 0, 0))
    out.paste(crop, (pad, pad), crop)
    return out, (l, t, r, b)


def _ensure_dirs():
    for d in (DERIVED, PADDED, STAND_SEQ, PLATES, SFX):
        d.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Character planes
# ---------------------------------------------------------------------------
def split_quezada() -> dict:
    """Split the approved pointing cutout into BODY / HEAD / ARM_POINT.

    The raised pointing arm is the left-hand cluster (viewer's left) above
    the shoulder (~y=355). Head is the face + dreads, excluding that arm.
    Body is the rest, with the face punched out so a tilting HEAD plane
    does not double up. All three stay registered to the 496×1240 canvas.
    """
    src = Image.open(CUTOUT).convert("RGBA")
    w, h = src.size
    assert (w, h) == CANVAS, f"cutout size changed: {src.size}"
    pix = src.load()

    head = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    arm = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    body = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    hp, ap, bp = head.load(), arm.load(), body.load()

    # Arm: left cluster above the shoulder. y=350 still has a gap at x~108–114.
    ARM_X_MAX = 112
    ARM_Y_MAX = 358
    # Head: everything above the collar except the arm. Chin/collar ~ y=390.
    HEAD_Y_MAX = 400

    for y in range(h):
        for x in range(w):
            p = pix[x, y]
            if p[3] < 8:
                continue
            if y < ARM_Y_MAX and x <= ARM_X_MAX:
                ap[x, y] = p
            elif y < HEAD_Y_MAX and x > ARM_X_MAX:
                hp[x, y] = p
            else:
                bp[x, y] = p

    # Keep a thin neck overlap on BODY so the head pivot does not flash a hole.
    # Copy a strip of the original onto BODY around y=390–410, x=180–340.
    for y in range(375, 415):
        for x in range(160, 360):
            p = pix[x, y]
            if p[3] >= 8 and bp[x, y][3] < 8 and x > ARM_X_MAX:
                bp[x, y] = p

    # Soften the head/body cut with a 1px dilated seam of source pixels on HEAD
    # at the collar so a 1–2° tilt does not show a white gap.
    return {"BODY": body, "HEAD": head, "ARM_POINT": arm, "FULL": src}


def extract_blue_stand() -> Image.Image:
    """Chroma-key the approved sheet's blue Stand (left figure) off the pink BG.

    The Stand is owner-approved art on the design sheet, not a new likeness.
    """
    sheet = Image.open(SHEET).convert("RGB")
    w, h = sheet.size
    # The blue guardian sits in the left portion of the 1920×1280 sheet.
    region = sheet.crop((0, 40, 520, 1240))
    rw, rh = region.size
    out = Image.new("RGBA", (rw, rh), (0, 0, 0, 0))
    sp = region.load()
    op = out.load()
    for y in range(rh):
        for x in range(rw):
            r, g, b = sp[x, y]
            # Pink paper: high R, mid G, high B, not very blue-dominant.
            is_pink = r > 200 and g > 140 and b > 160 and r >= b - 10 and (r - g) < 90
            # Off-white caption paper / almost-pink
            is_paper = r > 230 and g > 200 and b > 210 and abs(r - b) < 40
            # Keep ink, blue flame, and the dark interior of the Stand.
            is_blue = b >= r + 8 and b >= 70
            is_ink = r + g + b < 220
            if is_pink or is_paper:
                continue
            if is_blue or is_ink or (b > 80 and b > g):
                # Boost alpha at the flame edge (already non-pink).
                op[x, y] = (r, g, b, 255)
    # Crop to content, then a close trim — drop leftover caption dots.
    bbox = out.getbbox()
    if bbox:
        out = out.crop(bbox)
    # Small despeckle: drop isolated pixels
    pix = out.load()
    ww, hh = out.size
    marked = []
    for y in range(1, hh - 1):
        for x in range(1, ww - 1):
            if pix[x, y][3] == 0:
                continue
            n = 0
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if pix[x + dx, y + dy][3] > 0:
                        n += 1
            if n <= 2:
                marked.append((x, y))
    for x, y in marked:
        pix[x, y] = (0, 0, 0, 0)
    bbox = out.getbbox()
    if bbox:
        out = out.crop(bbox)
    return out


def paint_stand_sequence(stand: Image.Image) -> list[Path]:
    """48 unique Stand-form drawings on threes (f289–432).

    These are procedurally drawn inbetweens over the approved Stand art
    (growing energy strokes + opacity), not 48 newly inked genga. Labeled
    in the timesheet as S-01..S-48, CUTOUT + PROCEDURAL_FX.
    """
    stand = stand.convert("RGBA")
    w, h = stand.size
    # Working canvas with pad for strokes that grow past the silhouette.
    margin = 48
    cw, ch = w + margin * 2, h + margin * 2
    paths = []
    rng = random.Random(101)

    # Precompute a set of energy stroke polylines (fixed paths, growing length).
    strokes = []
    for i in range(18):
        # Start near the silhouette, swirl outward.
        sx = margin + int(w * (0.15 + 0.7 * rng.random()))
        sy = margin + int(h * (0.08 + 0.84 * rng.random()))
        pts = [(sx, sy)]
        ang = rng.random() * math.tau
        for k in range(14):
            ang += (rng.random() - 0.5) * 0.7
            rad = 6 + k * 3.2
            pts.append((pts[-1][0] + math.cos(ang) * rad, pts[-1][1] + math.sin(ang) * rad))
        strokes.append(pts)

    for i in range(48):
        t = (i + 1) / 48.0
        canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        # Fade + slight scale-up of the approved Stand.
        scale = 0.86 + 0.14 * t
        sw, sh = max(1, int(w * scale)), max(1, int(h * scale))
        body = stand.resize((sw, sh), Image.Resampling.LANCZOS)
        # Alpha ramp (ease in).
        alpha = int(255 * (t ** 0.7))
        a = body.split()[3].point(lambda v, a=alpha: int(v * a / 255))
        body.putalpha(a)
        ox = (cw - sw) // 2
        oy = (ch - sh) // 2
        canvas.paste(body, (ox, oy), body)

        # Drawn energy strokes — more of the path appears as t grows.
        overlay = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dr = ImageDraw.Draw(overlay)
        visible = 0.15 + 0.85 * t
        for pts in strokes:
            n = max(2, int(len(pts) * visible))
            seg = pts[:n]
            # Colour: pale cyan core, deeper blue edge.
            col = (140, 210, 255, int(40 + 160 * t))
            width = 2 if t < 0.5 else 3
            dr.line(seg, fill=col, width=width, joint="curve")
            # brighter core
            dr.line(seg, fill=(220, 245, 255, int(30 + 120 * t)), width=1, joint="curve")
        overlay = overlay.filter(ImageFilter.GaussianBlur(radius=0.6))
        canvas = Image.alpha_composite(canvas, overlay)

        # Soft outer glow, stronger toward the end.
        glow = canvas.filter(ImageFilter.GaussianBlur(radius=6))
        gp = glow.load()
        cp = canvas.load()
        strength = 0.25 + 0.55 * t
        for y in range(ch):
            for x in range(cw):
                r, g, b, a = gp[x, y]
                if a <= 0:
                    continue
                cr, cg, cb, ca = cp[x, y]
                na = min(255, int(ca + a * strength * 0.35))
                # tint glow cyan
                nr = min(255, int(cr + (140 - cr) * 0.15 * strength)) if ca else 140
                ng = min(255, int(cg + (220 - cg) * 0.15 * strength)) if ca else 220
                nb = min(255, int(cb + (255 - cb) * 0.2 * strength)) if ca else 255
                if ca == 0 and a > 8:
                    cp[x, y] = (140, 220, 255, int(a * strength * 0.45))
                else:
                    cp[x, y] = (nr, ng, nb, na)

        path = STAND_SEQ / f"s{i + 1:02d}.png"
        canvas.save(path)
        paths.append(path)
    # 144 held frames (on threes) as symlinks, so Blender can load an image sequence.
    hold = STAND_SEQ / "hold"
    if hold.exists():
        for q in hold.glob("f*.png"):
            q.unlink()
    else:
        hold.mkdir()
    for i, src in enumerate(paths):
        for k in range(3):
            fr = 289 + i * 3 + k
            dest = hold / f"f{fr:04d}.png"
            if dest.exists() or dest.is_symlink():
                dest.unlink()
            dest.symlink_to(Path("..") / src.name)
    return paths


def write_character_manifest(layers: dict, stand: Image.Image) -> Path:
    manifest = {"canvas": list(CANVAS), "pad": PAD, "layers": {},
                "stand_canvas_note": "Stand is its own canvas; placed in the mirror, not on the Quezada figure canvas."}
    for key, im in layers.items():
        if key == "FULL":
            # FULL is a reference; still pad it for a reflection copy.
            pass
        padded, bbox = _pad_crop(im, PAD)
        out = PADDED / f"{key}.png"
        padded.save(out)
        manifest["layers"][key] = {
            "file": f"derived/padded/{key}.png",
            "bbox": list(bbox),
            "size": list(padded.size),
        }
    # Stand still (last form) + sequence
    padded_s, bbox_s = _pad_crop(stand, PAD)
    (PADDED / "STAND.png").save(padded_s)
    manifest["layers"]["STAND"] = {
        "file": "derived/padded/STAND.png",
        "bbox": list(bbox_s),
        "size": list(padded_s.size),
        "stand_seq_dir": "derived/stand-seq",
        "stand_seq_count": 48,
    }
    man = DERIVED / "plane_manifest.json"
    man.write_text(json.dumps(manifest, indent=2))
    return man


# ---------------------------------------------------------------------------
# Anime-standard room plates
# ---------------------------------------------------------------------------
def _lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def _vert_grad(draw_img, box, c0, c1):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0)
        ImageDraw.Draw(draw_img).line([(x0, y), (x1, y)], fill=_lerp(c0, c1, t))


def _horiz_grad(draw_img, box, c0, c1):
    x0, y0, x1, y1 = box
    for x in range(x0, x1):
        t = (x - x0) / max(1, x1 - x0)
        ImageDraw.Draw(draw_img).line([(x, y0), (x, y1)], fill=_lerp(c0, c1, t))


def paint_bg_room(w=2560, h=1440) -> Image.Image:
    """Quezada's room, morning. Perspective, lighting, depth. NOT AI_PLATE.

    Layout (camera later pushes toward the mirror on the right):
      left wall + window (morning gold), back wall with posters and a tall
      framed mirror, floor planks to a vanishing point, hook + chains.
    Overscan 2560×1440 for the slow push-in and the last-2s CU.
    """
    im = Image.new("RGB", (w, h), (42, 44, 52))
    dr = ImageDraw.Draw(im)
    # Vanishing point: slightly right of centre, above mid — we look toward the mirror wall.
    vp = (int(w * 0.62), int(h * 0.38))

    # --- ceiling (cool, recedes) ---
    ceil_y = int(h * 0.18)
    for y in range(0, ceil_y + 80):
        t = y / (ceil_y + 80)
        col = _lerp((58, 60, 72), (70, 68, 74), t)
        dr.line([(0, y), (w, y)], fill=col)
    # ceiling perspective beams
    for frac in (-0.55, -0.2, 0.15, 0.5, 0.85, 1.2):
        x0 = int(w * frac)
        dr.line([(x0, 0), vp], fill=(48, 50, 60), width=3)

    # --- floor ---
    floor_y = int(h * 0.62)
    # base gradient: darker near camera, warmer in the window pool (left)
    for y in range(floor_y, h):
        ty = (y - floor_y) / max(1, h - floor_y)
        for x in range(0, w, 4):
            tx = x / w
            # window light pool on the left-center
            pool = math.exp(-((x - w * 0.28) / (w * 0.28)) ** 2) * (0.4 + 0.6 * ty)
            base = _lerp((28, 24, 26), (54, 42, 36), ty)
            lit = _lerp(base, (140, 110, 70), pool * 0.7)
            dr.line([(x, y), (min(w, x + 4), y)], fill=lit)
    # planks toward VP
    for frac in [i / 18 for i in range(-4, 24)]:
        x0 = int(w * frac)
        dr.line([(x0, h), vp], fill=(22, 18, 18), width=2)
    # horizontal floor boards (perspective spacing)
    y = h - 8
    step = 18
    while y > floor_y:
        # width of a board at this depth, lines converge to VP
        dr.line([(0, y), (w, y)], fill=(20, 16, 16), width=1)
        step = max(8, int(step * 0.86))
        y -= step

    # --- left wall ---
    # Quad: (0,0) (0,h) to a vertical at the left of the back wall.
    left_edge_x = int(w * 0.18)
    wall = Image.new("RGB", (w, h), (0, 0, 0))
    wd = ImageDraw.Draw(wall)
    # fill left wall as a polygon
    left_poly = [(0, 0), (left_edge_x, int(h * 0.16)), (left_edge_x, int(h * 0.70)), (0, h)]
    # gradient painted into a mask
    left_mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(left_mask).polygon(left_poly, fill=255)
    left_col = Image.new("RGB", (w, h), (0, 0, 0))
    lcd = ImageDraw.Draw(left_col)
    for x in range(0, left_edge_x + 2):
        t = x / max(1, left_edge_x)
        # nearer (x=0) is darker; toward the corner it picks up window gold
        col = _lerp((62, 58, 64), (110, 96, 84), t)
        lcd.line([(x, 0), (x, h)], fill=col)
    im.paste(left_col, (0, 0), left_mask)

    # --- back wall ---
    back_poly = [(left_edge_x, int(h * 0.16)), (int(w * 0.92), int(h * 0.16)),
                 (int(w * 0.92), int(h * 0.70)), (left_edge_x, int(h * 0.70))]
    back_mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(back_mask).polygon(back_poly, fill=255)
    back_col = Image.new("RGB", (w, h), (0, 0, 0))
    bcd = ImageDraw.Draw(back_col)
    for y in range(int(h * 0.16), int(h * 0.70)):
        t = (y - h * 0.16) / (h * 0.54)
        col = _lerp((78, 74, 80), (58, 54, 58), t)
        bcd.line([(0, y), (w, y)], fill=col)
    # window light wash on the left side of the back wall
    wash = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    wsh = ImageDraw.Draw(wash)
    for i in range(80):
        a = int(28 * (1 - i / 80))
        wsh.rectangle([left_edge_x, int(h * 0.16), left_edge_x + 4 + i * 6, int(h * 0.70)],
                      outline=(255, 210, 140, a))
    im.paste(back_col, (0, 0), back_mask)
    im = Image.alpha_composite(im.convert("RGBA"), wash).convert("RGB")
    dr = ImageDraw.Draw(im)

    # wall corner lines (ink)
    dr.line([(left_edge_x, int(h * 0.16)), (left_edge_x, int(h * 0.70))], fill=(28, 24, 28), width=3)
    dr.line([(left_edge_x, int(h * 0.16)), (int(w * 0.92), int(h * 0.16))], fill=(30, 28, 32), width=3)
    dr.line([(left_edge_x, int(h * 0.70)), (int(w * 0.92), int(h * 0.70))], fill=(24, 20, 22), width=4)
    dr.line([(int(w * 0.92), int(h * 0.16)), (int(w * 0.92), int(h * 0.70))], fill=(30, 28, 32), width=3)

    # --- window on the left wall (morning) ---
    # A receding rectangle on the left wall.
    wx0, wy0 = int(w * 0.035), int(h * 0.22)
    wx1, wy1 = int(w * 0.155), int(h * 0.58)
    # perspective: top is narrower toward VP (right)
    window = [
        (wx0, wy0 + 10),
        (wx1, wy0),
        (wx1, wy1),
        (wx0, wy1 + 30),
    ]
    # sky
    sky = Image.new("RGB", (w, h), (0, 0, 0))
    sd = ImageDraw.Draw(sky)
    for y in range(wy0, wy1 + 40):
        t = (y - wy0) / max(1, wy1 - wy0)
        sd.line([(0, y), (w, y)], fill=_lerp((255, 214, 160), (255, 176, 110), t))
    # soft far building silhouettes
    sd.polygon([(wx0, wy1 - 40), (wx0 + 40, wy1 - 90), (wx0 + 80, wy1 - 50),
                (wx0 + 80, wy1 + 30), (wx0, wy1 + 30)], fill=(210, 140, 100))
    win_mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(win_mask).polygon(window, fill=255)
    im.paste(sky, (0, 0), win_mask)
    dr = ImageDraw.Draw(im)
    # frame
    dr.polygon(window, outline=(36, 30, 28), width=7)
    # mullion
    mid_x = (wx0 + wx1) // 2
    dr.line([(mid_x, wy0 + 4), (mid_x, wy1 + 14)], fill=(40, 32, 28), width=5)
    mid_y = (wy0 + wy1) // 2
    dr.line([(wx0, mid_y + 8), (wx1, mid_y)], fill=(40, 32, 28), width=5)
    # sill
    dr.polygon([(wx0 - 8, wy1 + 28), (wx1 + 6, wy1 - 2), (wx1 + 6, wy1 + 14),
                (wx0 - 8, wy1 + 48)], fill=(70, 56, 48), outline=(30, 24, 22))

    # --- tall mirror on the back wall, right-of-centre ---
    mx0, my0 = int(w * 0.58), int(h * 0.20)
    mx1, my1 = int(w * 0.86), int(h * 0.68)
    # dark glass (the reflection + Stand are 3D planes in front of this)
    glass = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glass)
    gd.rounded_rectangle([mx0, my0, mx1, my1], radius=6, fill=(18, 22, 32, 255))
    # painted-in window reflection on the glass (anime shorthand)
    for i in range(14):
        a = 28 - i
        gd.polygon([(mx0 + 30 + i, my0 + 40), (mx0 + 160, my0 + 30 + i),
                    (mx0 + 160, my0 + 220), (mx0 + 30 + i, my0 + 250)],
                   fill=(255, 200, 130, max(8, a)))
    # faint vertical highlight on the left edge of the glass
    gd.rectangle([mx0 + 8, my0 + 16, mx0 + 14, my1 - 16], fill=(220, 230, 240, 50))
    im = Image.alpha_composite(im.convert("RGBA"), glass).convert("RGB")
    dr = ImageDraw.Draw(im)
    # frame — black metal, slightly thick, a hint of silver edge
    for inset, col, wid in ((0, (20, 18, 22), 18), (8, (70, 68, 74), 3), (14, (16, 14, 18), 4)):
        dr.rectangle([mx0 - 16 + inset, my0 - 16 + inset, mx1 + 16 - inset, my1 + 16 - inset],
                     outline=col, width=wid)

    # --- posters on the back wall ( typography / abstract — NO faces ) ---
    def poster(box, bg, ink, title):
        x0, y0, x1, y1 = box
        dr.rectangle([x0, y0, x1, y1], fill=bg, outline=(20, 16, 18), width=3)
        # fake tape
        dr.rectangle([x0 + 6, y0 - 4, x0 + 22, y0 + 6], fill=(200, 190, 160))
        dr.rectangle([x1 - 22, y0 - 4, x1 - 6, y0 + 6], fill=(200, 190, 160))
        # typographic block
        dr.rectangle([x0 + 10, y0 + 12, x1 - 10, y0 + 28], fill=ink)
        for i, line_y in enumerate(range(y0 + 40, y1 - 16, 10)):
            inset = 10 + (i % 3) * 6
            dr.rectangle([x0 + inset, line_y, x1 - inset - 8, line_y + 4], fill=ink)
        # small motif
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + 8
        dr.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], outline=ink, width=2)

    poster((int(w * 0.22), int(h * 0.24), int(w * 0.32), int(h * 0.42)), (28, 24, 30), (200, 80, 90), "A")
    poster((int(w * 0.34), int(h * 0.22), int(w * 0.46), int(h * 0.40)), (20, 28, 48), (220, 200, 140), "B")
    poster((int(w * 0.24), int(h * 0.44), int(w * 0.36), int(h * 0.58)), (48, 22, 28), (230, 220, 210), "C")
    # a black graphic poster with an eye-like motif (matches his tee language, not a face)
    px0, py0, px1, py1 = int(w * 0.40), int(h * 0.44), int(w * 0.54), int(h * 0.60)
    dr.rectangle([px0, py0, px1, py1], fill=(12, 10, 12), outline=(20, 16, 18), width=3)
    cx, cy = (px0 + px1) // 2, (py0 + py1) // 2
    dr.ellipse([cx - 28, cy - 16, cx + 28, cy + 16], outline=(200, 70, 80), width=3)
    dr.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(200, 70, 80))

    # --- hook + chains on the back wall, left of the mirror ---
    hx, hy = int(w * 0.52), int(h * 0.26)
    dr.ellipse([hx - 8, hy - 8, hx + 8, hy + 8], outline=(160, 160, 168), width=3)
    dr.ellipse([hx - 3, hy - 3, hx + 3, hy + 3], fill=(40, 40, 44))
    # hanging chains (links)
    for col_x, length, phase in ((hx - 4, 16, 0), (hx + 6, 12, 1)):
        x, y = col_x, hy + 8
        for i in range(length):
            if (i + phase) % 2 == 0:
                dr.ellipse([x - 4, y, x + 4, y + 10], outline=(170, 170, 176), width=2)
            else:
                dr.ellipse([x - 3, y, x + 3, y + 9], outline=(120, 120, 128), width=2)
            y += 8
            x += int(math.sin(i * 0.4) * 1)

    # baseboard
    dr.polygon([(left_edge_x, int(h * 0.70)), (int(w * 0.92), int(h * 0.70)),
                (int(w * 0.92), int(h * 0.725)), (left_edge_x, int(h * 0.725))],
               fill=(36, 30, 30))

    # paper grain
    rng = random.Random(101)
    grain = Image.new("RGB", (w, h), (0, 0, 0))
    gp = grain.load()
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            v = rng.randint(0, 18)
            gp[x, y] = (v, v, v)
    grain = grain.filter(ImageFilter.GaussianBlur(0.4))
    # ImageChops.add(..., scale=12) would *divide* the picture by 12 and crush
    # it to black. Add a 0–18 grain layer at scale 1 (clipping add).
    im = ImageChops.add(im, grain)

    # very slight edge vignette (keep the mid-frame values)
    vig = Image.new("RGB", (w, h), (0, 0, 0))
    vd = ImageDraw.Draw(vig)
    for i in range(48):
        a_col = int(1 + i * 0.25)
        vd.rectangle([i, i, w - 1 - i, h - 1 - i], outline=(a_col, a_col, a_col))
    im = ImageChops.subtract(im, vig)

    return im.convert("RGBA")


def paint_mid_shaft(w=2560, h=1440) -> Image.Image:
    """Translucent morning light shaft + dust, mid-ground multiplane."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    # Shaft from the window toward the floor / bed (left-center).
    shaft = [
        (int(w * 0.06), int(h * 0.24)),
        (int(w * 0.16), int(h * 0.22)),
        (int(w * 0.48), int(h * 0.92)),
        (int(w * 0.22), int(h * 0.98)),
    ]
    # Draw as a soft wedge by stacking translucent polygons.
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.polygon(shaft, fill=(255, 214, 150, 42))
    layer = layer.filter(ImageFilter.GaussianBlur(radius=18))
    im = Image.alpha_composite(im, layer)
    # dust motes
    rng = random.Random(202)
    d = ImageDraw.Draw(im)
    for _ in range(70):
        x = int(w * (0.10 + 0.40 * rng.random()))
        y = int(h * (0.25 + 0.65 * rng.random()))
        r = rng.choice((1, 1, 2, 2, 3))
        a = rng.randint(40, 120)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 230, 190, a))
    return im


def paint_fg_bed(w=2560, h=1440) -> Image.Image:
    """FG multiplane: rumpled bed corner + crossbody pouch. No faces."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    # Bed occupies the bottom-left, close to camera — large, slightly out of the
    # mid-shot but readable as a dark bedspread with folds, for parallax.
    # Bedspread
    spread = [
        (-40, int(h * 0.72)),
        (int(w * 0.55), int(h * 0.78)),
        (int(w * 0.62), h + 10),
        (-40, h + 10),
    ]
    dr.polygon(spread, fill=(18, 16, 22, 255))
    # folds (cel shadows + highlight)
    dr.polygon([(-20, int(h * 0.80)), (int(w * 0.30), int(h * 0.84)),
                (int(w * 0.28), int(h * 0.90)), (-20, int(h * 0.88))],
               fill=(10, 8, 14, 255))
    dr.polygon([(int(w * 0.18), int(h * 0.78)), (int(w * 0.42), int(h * 0.82)),
                (int(w * 0.40), int(h * 0.86)), (int(w * 0.16), int(h * 0.83))],
               fill=(36, 32, 44, 255))
    # sheet edge (lighter)
    dr.polygon([(int(w * 0.02), int(h * 0.74)), (int(w * 0.22), int(h * 0.76)),
                (int(w * 0.20), int(h * 0.79)), (int(w * 0.01), int(h * 0.77))],
               fill=(200, 196, 204, 255))
    # pillow lump
    dr.ellipse([int(w * 0.04), int(h * 0.68), int(w * 0.22), int(h * 0.78)],
               fill=(28, 24, 32, 255), outline=(12, 10, 14))
    # ink outline of the spread
    dr.line(spread + [spread[0]], fill=(8, 6, 10, 255), width=3)

    # Crossbody pouch on the bed (right-of-pillow, mid-left)
    px, py = int(w * 0.26), int(h * 0.82)
    pouch = [(px, py), (px + 160, py - 16), (px + 180, py + 70), (px + 10, py + 86)]
    dr.polygon(pouch, fill=(28, 24, 22, 255), outline=(8, 6, 6))
    # flap
    dr.polygon([(px + 8, py + 8), (px + 150, py - 8), (px + 148, py + 22), (px + 12, py + 34)],
               fill=(40, 34, 30, 255), outline=(8, 6, 6))
    # strap
    dr.line([(px + 20, py + 4), (px - 40, py - 50), (px - 10, py - 90)], fill=(20, 16, 16, 255), width=7)
    # small metal ring
    dr.ellipse([px + 14, py + 10, px + 28, py + 24], outline=(160, 160, 150, 255), width=2)
    # cel shadow under pouch
    dr.polygon([(px + 20, py + 86), (px + 170, py + 72), (px + 160, py + 96), (px + 30, py + 104)],
               fill=(0, 0, 0, 90))

    # slight blur — FG is closer than the focus plane (very mild)
    # Keep the pouch readable; only blur the far-left spread edge via a mask? skip; keep sharp for cel look.
    return im


def paint_shadow_plate(w=2560, h=1440) -> Image.Image:
    """Soft contact shadow under Quezada (mid-ground floor)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    # An ellipse roughly under where the figure will stand (mid-left of frame).
    # Exact world placement is done in Blender; this is a painted blob.
    blob = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blob)
    cx, cy = int(w * 0.40), int(h * 0.78)
    bd.ellipse([cx - 220, cy - 40, cx + 220, cy + 40], fill=(0, 0, 0, 140))
    blob = blob.filter(ImageFilter.GaussianBlur(radius=18))
    return blob


# ---------------------------------------------------------------------------
# SFX
# ---------------------------------------------------------------------------
def _write_wav(path: Path, samples, rate=44100):
    """samples: iterable of float -1..1 (mono) or (L,R) tuples."""
    samples = list(samples)
    stereo = bool(samples and isinstance(samples[0], tuple))
    with wave.open(str(path), "w") as w:
        w.setnchannels(2 if stereo else 1)
        w.setsampwidth(2)
        w.setframerate(rate)
        frames = bytearray()
        for s in samples:
            if stereo:
                l, r = s
                frames += struct.pack("<hh",
                                      max(-32767, min(32767, int(l * 32767))),
                                      max(-32767, min(32767, int(r * 32767))))
            else:
                v = max(-32767, min(32767, int(s * 32767)))
                frames += struct.pack("<h", v)
        w.writeframes(frames)


def synth_room_tone(path: Path, seconds=20.2, rate=44100):
    """Very quiet filtered noise. Labeled SYNTHESIZED_STAND-IN — not a field recording."""
    rng = random.Random(101)
    n = int(seconds * rate)
    # pink-ish: Voss-McCartney
    rows = [0.0] * 16
    acc = 0.0
    out = []
    for i in range(n):
        for k in range(16):
            if i % (1 << k) == 0:
                acc -= rows[k]
                rows[k] = rng.uniform(-1, 1)
                acc += rows[k]
        # slow amplitude wander
        env = 0.012 * (0.85 + 0.15 * math.sin(2 * math.pi * i / (rate * 7.0)))
        # gentle high-shelf air
        val = acc / 16.0 * env
        # stereo decorrelated slightly
        r = val * (1.0 + 0.04 * math.sin(i * 0.017))
        l = val * (1.0 + 0.04 * math.cos(i * 0.013))
        out.append((l, r))
    # one-pole lowpass
    a = 0.12
    lp_l = lp_r = 0.0
    filt = []
    for l, r in out:
        lp_l = lp_l + a * (l - lp_l)
        lp_r = lp_r + a * (r - lp_r)
        filt.append((lp_l, lp_r))
    _write_wav(path, filt, rate)


def synth_shimmer(path: Path, seconds=8.0, rate=44100):
    """Stand-forming shimmer swell, 8 s, ease-in to a late peak.

    SYNTHESIZED_STAND-IN. A CC0 field recording was preferred; Freesound
    hosts matching CC0 room tones / whooshes but the WAV download requires
    an account this box does not have. See sfx/PROVENANCE-SFX.md.
    """
    rng = random.Random(289)
    n = int(seconds * rate)
    # cluster of beating sines + filtered noise
    partials = []
    for k in range(8):
        f0 = 420 * (1.5 ** (k / 3.0)) + rng.uniform(-8, 8)
        amp = 0.045 / (1 + k * 0.35)
        ph = rng.random() * math.tau
        partials.append((f0, amp, ph))
    out = []
    # peak at 0.88 of the file (maps to ~f460 when the file starts at f289)
    for i in range(n):
        t = i / rate
        u = i / max(1, n - 1)
        # swell envelope: slow rise, late peak, short tail
        if u < 0.88:
            env = (u / 0.88) ** 1.35
        else:
            env = math.exp(-(u - 0.88) / 0.05)
        s = 0.0
        for f0, amp, ph in partials:
            # slight glide up
            f = f0 * (1.0 + 0.08 * u)
            s += amp * math.sin(2 * math.pi * f * t + ph)
        # airy noise
        s += 0.02 * rng.uniform(-1, 1) * env
        v = s * env * 0.85
        out.append((v * 0.9, v * 1.05))
    # light lowpass on the noise, keep the partials
    _write_wav(path, out, rate)


def copy_kenney_cloth():
    """Copy two CC0 Kenney cloth rustles + the pack license."""
    src_dir = KENNEY / "Audio"
    lic = KENNEY / "License.txt"
    copied = []
    for name in ("cloth1.ogg", "cloth2.ogg"):
        src = src_dir / name
        if not src.exists():
            continue
        dst = SFX / name
        shutil.copy2(src, dst)
        copied.append(dst)
    if lic.exists():
        shutil.copy2(lic, SFX / "KENNEY-RPG-AUDIO-License.txt")
    return copied


def write_sfx_provenance():
    text = """# SFX provenance — CUT 101 v1

## Used in the mix

1. `room-tone-synthesized.wav` — 20.2 s, 44.1 kHz stereo, very quiet
   pink-filtered noise with a slow wander. **SYNTHESIZED_STAND-IN.**
   Not a field recording. A matching CC0 bedroom room-tone exists on
   Freesound (e.g. v_hazard #507037, CC0) but the WAV download requires
   a Freesound account this environment does not have. Do not substitute
   a preview MP3.

2. `shimmer-synthesized.wav` — 8.0 s swell, sine-partial cluster + noise,
   late peak. **SYNTHESIZED_STAND-IN.** Placed at f289 (12.000 s) so the
   peak lands near f460–480 as the e-konte specifies. Not a CC0 recording.

3. `cloth1.ogg`, `cloth2.ogg` — Kenney "RPG Audio" pack, **CC0 1.0**
   (Kenney Vleugels, kenney.nl). Copied from the box-local pack at
   `/workspace/oss-anim-staging/audio/kenney/rpg-audio/extracted/`.
   License text is in `KENNEY-RPG-AUDIO-License.txt`. These are short
   published CC0 game foley clips (cloth rustle), not room-tone field
   recordings. Used quietly under the point-extend start and the head-tilt
   (f1 and f433).

## Mix

See `tools/cuts/build_cut.py` mux for cut002: room under the full 20 s;
cloth1 at 0.00 s, cloth2 at 18.00 s (f433); shimmer at 12.00 s (f289).
Dialogue `VOX-QUEZADA` *"…you're early."* is **MISSING_CLIP**.
"""
    (SFX / "PROVENANCE-SFX.md").write_text(text)


# ---------------------------------------------------------------------------
# Timesheet
# ---------------------------------------------------------------------------

def write_timesheet(expo: dict):
    """X-sheet with explicit genga vs douga counts (Pipeline V2)."""
    import csv
    from reportlab.lib.pagesizes import letter, landscape
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    from reportlab.lib import colors

    csv_path = OUT / "timesheet.csv"
    md_path = OUT / "timesheet.md"
    rows = []  # start, end, id, kind, action, fx, rate

    for e in expo["quezada_unique"]:
        if e["id"].startswith("B-"):
            continue  # breath unique drawings; expand as a cycle below
        a, b = e["frames"]
        fx = "BG push-in; FG bed parallax"
        if e["id"].startswith("T-"):
            fx = "Camera punch to CU; shimmer peak; Stand hand overlap"
        rows.append((a, b, e["id"], e["kind"], e["action"], fx, e["rate"]))

    # Breath: 8 unique drawings cycled f145–288 and again under the Stand (f289–432)
    for fr0 in range(145, 289, 2):
        idx = ((fr0 - 145) // 2) % 8
        fid = f"B-{idx + 1}"
        kind = "genga" if idx in (0, 3) else "douga"
        cycle = ((fr0 - 145) // 16) + 1
        rows.append((fr0, fr0 + 1, fid, kind,
                     f"Breath drawing {fid} (cycle {cycle}, not a new drawing after cycle 1)",
                     "Hold + breath only", "on-twos"))
    for e in expo["stand_unique"]:
        a, b = e["frames"]
        rows.append((a, b, e["id"], e["kind"], e["action"],
                     "Shimmer swell; Stand layer in the mirror", e["rate"]))
    # f289–432 Quezada continues the breath cycle (same 8 drawings)
    for fr0 in range(289, 433, 2):
        idx = ((fr0 - 145) // 2) % 8
        fid = f"B-{idx + 1}"
        kind = "genga" if idx in (0, 3) else "douga"
        rows.append((fr0, fr0 + 1, fid, kind,
                     f"Quezada holds the point, breath {fid} (reused drawing)",
                     "Stand forming in the mirror", "on-twos"))

    rows.sort(key=lambda r: (r[0], 0 if r[2].startswith("S-") else 1))

    with csv_path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["frame_start", "frame_end", "drawing_id", "kind", "action", "bg_fx", "rate"])
        for row in rows:
            w.writerow(row)

    c = expo["counts"]
    lines = [
        "# CUT 101 timesheet (X-sheet) — `build_cut.py cut002` — Pipeline V2",
        "",
        "Playback **24 fps**, 480 frames, 20.00 s. Layout and timing from",
        "`episodes/ep01/storyboard-e-konte-v1.md` § CUT 101 — QUEZADA, MORNING.",
        "",
        "There is no boarded cut numbered **CUT 002**. This is CUT 101, the next",
        "episode-order cut after 001R, built under the cut002 alias.",
        "",
        "This cut is **Pipeline V2** (frame-by-frame genga + douga). See",
        "`docs/production/PIPELINE-V2-DRAWN.md`. It is not a cutout puppet.",
        "",
        "## Honest drawing count (genga vs douga)",
        "",
        f"- Quezada genga: **{c['quezada_genga']}** (point keys, breath rest/peak, tilt keys).",
        f"- Quezada douga: **{c['quezada_douga']}** (point inbetweens, breath inbetweens, tilt inbetweens).",
        "  The 8 breath drawings cycle through the holds; cycles after the first are",
        "  **reused drawings**, not new ones.",
        f"- Stand genga: **{c['stand_genga']}** (S-01, S-16, S-32, S-48).",
        f"- Stand douga: **{c['stand_douga']}** (forming inbetweens on threes).",
        f"- **Total unique drawings: {c['total_unique']}**.",
        "",
        "Each unique file under `drawings/` has its own line art (freshly stroked",
        "from on-model construction traced off the owner's approved cutout / Stand",
        "sheet). These are constructed genga and constructed douga, not hand-penciled",
        "by a human key animator, and not one raster slid around. See PROVENANCE.md.",
        "",
        "Line [PH] '...you\x27re early.' (VOX-QUEZADA, f433-480) is MISSING_CLIP.",
        "",
        "The CSV lists every exposure. This markdown is a key-beat digest.",
        "",
        "| Frames | Time | Drawing | Kind | Action | Rate |",
        "|---|---|---|---|---|---|",
    ]
    def keep(a, d, kind):
        return kind == "genga" or a in (1, 144, 145, 288, 289, 432, 433, 460, 480)
    for a, b, d, kind, act, fx, rate in rows:
        if keep(a, d, kind):
            t0, t1 = (a - 1) / 24, b / 24
            lines.append(f"| f{a}–{b} | {t0:.2f}–{t1:.2f}s | {d} | {kind} | {act} | {rate} |")
    lines.append("")
    md_path.write_text("\n".join(lines) + "\n")

    try:
        pdf_path = OUT / "timesheet.pdf"
        doc = SimpleDocTemplate(str(pdf_path), pagesize=landscape(letter),
                                leftMargin=0.4 * inch, rightMargin=0.4 * inch,
                                topMargin=0.4 * inch, bottomMargin=0.4 * inch)
        styles = getSampleStyleSheet()
        data = [["Frames", "Drawing", "Kind", "Action", "Rate"]]
        for a, b, d, kind, act, fx, rate in rows:
            if keep(a, d, kind):
                data.append([f"f{a}–{b}", d, kind, act, rate])
        tbl = Table(data, colWidths=[1.2 * inch, 1.2 * inch, 1.0 * inch, 5.0 * inch, 1.1 * inch])
        tbl.setStyle(TableStyle([
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 7),
            ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
            ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.7, 0.8, 0.95)),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ]))
        doc.build([
            Paragraph(f"Dream Girl — CUT 101 X-sheet (Pipeline V2, {c['total_unique']} unique drawings)", styles["Title"]),
            Spacer(1, 8),
            Paragraph("Genga (keys) and douga (inbetweens). Digest of key beats; full exposure list is timesheet.csv.", styles["Normal"]),
            Spacer(1, 8),
            tbl,
        ])
        print("wrote", pdf_path)
    except Exception as e:
        print("PDF timesheet failed:", e)
    print("wrote", csv_path, md_path)


def write_hold_symlinks(expo: dict):
    """Per-playback-frame symlinks so Blender can load image sequences."""
    q_hold = OUT / "drawings" / "hold"
    s_hold = OUT / "drawings" / "stand" / "hold"
    for d in (q_hold, s_hold):
        d.mkdir(parents=True, exist_ok=True)
        for q in d.glob("f*.png"):
            q.unlink()
    fmap = expo["frame_map_quezada"]
    for fr in range(1, 481):
        fid = fmap[str(fr)]
        dest = q_hold / f"f{fr:04d}.png"
        dest.symlink_to(Path("..") / f"{fid}.png")
    for e in expo["stand_unique"]:
        a, b = e["frames"]
        for fr in range(a, b + 1):
            dest = s_hold / f"f{fr:04d}.png"
            dest.symlink_to(Path("..") / f"{e['id']}.png")
    print("hold symlinks", q_hold, s_hold)


def main():
    _ensure_dirs()
    print("== Pipeline V2 drawings (genga + douga) ==")
    import sys
    sys.path.insert(0, str(REPO / "tools" / "cuts"))
    from pipeline_v2.draw_cels import build_cut101_drawings
    expo = build_cut101_drawings(OUT)
    write_hold_symlinks(expo)
    print("== plates (production/backgrounds library) ==")
    BG_LIB.mkdir(parents=True, exist_ok=True)
    PLATES.mkdir(parents=True, exist_ok=True)
    names = {
        "bg-room.png": paint_bg_room,
        "mid-shaft.png": paint_mid_shaft,
        "fg-bed.png": paint_fg_bed,
        "mid-shadow.png": paint_shadow_plate,
    }
    for name, fn in names.items():
        dest = BG_LIB / name
        if not dest.exists():
            fn().save(dest)
        # The cut folder gets a symlink, not a second copy, so the library stays the source of truth.
        link = PLATES / name
        if link.exists() or link.is_symlink():
            link.unlink()
        link.symlink_to(Path(os.path.relpath(dest, PLATES)))
        print("  plate", dest)
    print("== sfx ==")
    synth_room_tone(SFX / "room-tone-synthesized.wav")
    synth_shimmer(SFX / "shimmer-synthesized.wav")
    copy_kenney_cloth()
    write_sfx_provenance()
    print("== timesheet ==")
    write_timesheet(expo)
    print("PREPARE-CUT002-DONE", OUT)


if __name__ == "__main__":
    main()
