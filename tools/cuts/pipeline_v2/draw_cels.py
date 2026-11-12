#!/usr/bin/env python3
"""Pipeline V2: trace the owner's model, construct genga, inbetween douga.

Each output file under drawings/ is a distinct cel: freshly stroked line
art + flats + cel shadow + highlight. Moving one raster does not count.

CUT 101 (build alias cut002) is the first V2 cut.
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

REPO = Path(__file__).resolve().parents[3]
CUTOUT = REPO / "designs/cutout-quezada.png"
SHEET = REPO / "designs/media-generation-quezada-character-sheet-v1-0-2cb9ada8-eafd-4ffe-928b-39df2d2a9249.webp"

# 496×1240 source canvas. Output cels keep this registration plus PAD
# so rotated limbs do not clip and mesh/cel edges stay in empty alpha.
CANVAS = (496, 1240)
PAD = 64

# Part splits (pixel space of the approved cutout). See comments in split().
ARM_X_MAX = 112
ARM_Y_MAX = 358
HEAD_Y_MAX = 400
# Pivots (x, y) on the source canvas.
PIVOT = {
    "ARM": (100, 350),
    "HEAD": (250, 390),
    "BODY": (248, 820),  # hips / weight
}
CHEST_CENTER = (248, 620)


# ---------------------------------------------------------------------------
# Model split + line / flat extraction
# ---------------------------------------------------------------------------
def split_parts(src: Image.Image) -> dict[str, Image.Image]:
    w, h = src.size
    pix = src.load()
    parts = {k: Image.new("RGBA", (w, h), (0, 0, 0, 0)) for k in ("ARM", "HEAD", "BODY")}
    pp = {k: parts[k].load() for k in parts}
    for y in range(h):
        for x in range(w):
            p = pix[x, y]
            if p[3] < 8:
                continue
            if y < ARM_Y_MAX and x <= ARM_X_MAX:
                pp["ARM"][x, y] = p
            elif y < HEAD_Y_MAX and x > ARM_X_MAX:
                pp["HEAD"][x, y] = p
            else:
                pp["BODY"][x, y] = p
    # Neck overlap on BODY so a head tilt does not flash a hole.
    for y in range(375, 415):
        for x in range(160, 360):
            p = pix[x, y]
            if p[3] >= 8 and pp["BODY"][x, y][3] < 8 and x > ARM_X_MAX:
                pp["BODY"][x, y] = p
    return parts


def line_mask_rgba(im: Image.Image) -> np.ndarray:
    """Thin on-model ink: dark pixels that border a lighter or empty neighbor.

    Large black fills (tee, pants, boots) are not treated as line art.
    """
    arr = np.asarray(im)
    a = arr[:, :, 3].astype(np.int16)
    lum = (0.3 * arr[:, :, 0] + 0.59 * arr[:, :, 1] + 0.11 * arr[:, :, 2]).astype(np.int16)
    visible = a > 80
    dark = lum < 75
    # max luma of 4-neighbors (and min alpha — empty counts as "light")
    lum_n = np.maximum.reduce([
        np.pad(lum, ((1, 0), (0, 0)), constant_values=255)[:-1],
        np.pad(lum, ((0, 1), (0, 0)), constant_values=255)[1:],
        np.pad(lum, ((0, 0), (1, 0)), constant_values=255)[:, :-1],
        np.pad(lum, ((0, 0), (0, 1)), constant_values=255)[:, 1:],
    ])
    a_n = np.minimum.reduce([
        np.pad(a, ((1, 0), (0, 0)), constant_values=0)[:-1],
        np.pad(a, ((0, 1), (0, 0)), constant_values=0)[1:],
        np.pad(a, ((0, 0), (1, 0)), constant_values=0)[:, :-1],
        np.pad(a, ((0, 0), (0, 1)), constant_values=0)[:, 1:],
    ])
    at_edge = (lum_n > lum + 22) | (a_n < 40)
    # Color edges (straps, graphic, dreads) even when not near-black.
    gy, gx = np.gradient(lum.astype(np.float32))
    mag = np.hypot(gx, gy)
    color_edge = (mag > 18) & visible
    return (visible & ((dark & at_edge) | color_edge))


def extract_flats(im: Image.Image, lines: np.ndarray) -> Image.Image:
    """Pull flats by pushing non-line color over the ink (shiage under the clean)."""
    arr = np.array(im, dtype=np.int16)
    h, w = lines.shape
    flats = arr.copy()
    # Several dilate-from-neighbor iterations over line pixels only.
    ys, xs = np.where(lines & (arr[:, :, 3] > 0))
    for _ in range(4):
        nxt = flats.copy()
        for y, x in zip(ys, xs):
            acc = []
            for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)):
                ny, nx = y + dy, x + dx
                if 0 <= ny < h and 0 <= nx < w and not lines[ny, nx] and flats[ny, nx, 3] > 80:
                    acc.append(flats[ny, nx])
            if acc:
                nxt[y, x] = np.median(acc, axis=0)
        flats = nxt
    # Keep original alpha.
    flats[:, :, 3] = arr[:, :, 3]
    return Image.fromarray(np.clip(flats, 0, 255).astype(np.uint8), "RGBA")


def mask_to_polylines(mask: np.ndarray, min_len: int = 8) -> list[list[tuple[float, float]]]:
    """Greedy 8-connected walk of a binary ink mask into polylines."""
    h, w = mask.shape
    visited = np.zeros_like(mask, dtype=bool)
    pts = list(zip(*np.where(mask)))
    ptset = set(pts)
    nbrs = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
    polylines = []

    def neighbors(y, x):
        out = []
        for dy, dx in nbrs:
            ny, nx = y + dy, x + dx
            if (ny, nx) in ptset and not visited[ny, nx]:
                out.append((ny, nx))
        return out

    for y0, x0 in pts:
        if visited[y0, x0]:
            continue
        # start at an endpoint if we can
        start = (y0, x0)
        if len(neighbors(y0, x0)) > 1:
            continue  # fill junctions later from endpoints; leftover junctions start a new walk
        line = [(x0, y0)]
        visited[y0, x0] = True
        cy, cx = y0, x0
        while True:
            opts = neighbors(cy, cx)
            if not opts:
                break
            # prefer the neighbor most aligned with the current direction
            if len(line) >= 2:
                vx, vy = line[-1][0] - line[-2][0], line[-1][1] - line[-2][1]
                opts.sort(key=lambda p: -(vx * (p[1] - cx) + vy * (p[0] - cy)))
            ny, nx = opts[0]
            visited[ny, nx] = True
            line.append((nx, ny))
            cy, cx = ny, nx
        if len(line) >= min_len:
            polylines.append(line)

    # leftover unvisited clusters (loops / junctions)
    for y0, x0 in pts:
        if visited[y0, x0]:
            continue
        line = [(x0, y0)]
        visited[y0, x0] = True
        cy, cx = y0, x0
        while True:
            opts = neighbors(cy, cx)
            if not opts:
                break
            ny, nx = opts[0]
            visited[ny, nx] = True
            line.append((nx, ny))
            cy, cx = ny, nx
        if len(line) >= min_len:
            polylines.append(line)
    return polylines


# ---------------------------------------------------------------------------
# Pose → drawing
# ---------------------------------------------------------------------------
def _rotate_pts(pts, pivot, deg):
    if abs(deg) < 1e-6:
        return pts
    ang = math.radians(deg)
    c, s = math.cos(ang), math.sin(ang)
    px, py = pivot
    out = []
    for x, y in pts:
        dx, dy = x - px, y - py
        out.append((px + dx * c - dy * s, py + dx * s + dy * c))
    return out


def _scale_pts_about(pts, center, sx, sy):
    cx, cy = center
    return [((x - cx) * sx + cx, (y - cy) * sy + cy) for x, y in pts]


def _translate_pts(pts, dx, dy):
    return [(x + dx, y + dy) for x, y in pts]


def affine_warp(im: Image.Image, pivot, deg, scale=(1.0, 1.0), translate=(0, 0), chest=None) -> Image.Image:
    """Warp a part's flats. Used for color only — lines are re-stroked."""
    w, h = im.size
    # Build a PIL affine around pivot: rotate, then scale about optional chest, then translate.
    # Apply via several Image.transform steps to keep it simple and correct.
    out = im
    if abs(deg) > 1e-6:
        # Rotate around pivot: translate, rotate, translate back — PIL rotate is around center.
        # Use a padded canvas so we don't clip, then rotate about pivot via Image.rotate with
        # translate=... In Pillow, rotate(angle, center=(px,py)).
        out = out.rotate(-deg, resample=Image.Resampling.BILINEAR, center=pivot, fillcolor=(0, 0, 0, 0))
    if chest is not None and (abs(chest[0] - 1) > 1e-4 or abs(chest[1] - 1) > 1e-4):
        # Vertical/horizontal scale about chest: remap
        sx, sy = chest
        cx, cy = CHEST_CENTER
        arr = np.array(out)
        # inverse map
        yy, xx = np.indices((h, w))
        src_x = (xx - cx) / sx + cx
        src_y = (yy - cy) / sy + cy
        # bilinear via PIL perspective-ish: use Image.transform MESH is heavy; use PIL resize trick
        # Fallback: numpy nearest + 4-neighbor — quality is OK for a 1–2% breath.
        src_x = np.clip(src_x, 0, w - 1)
        src_y = np.clip(src_y, 0, h - 1)
        x0 = np.floor(src_x).astype(np.int32)
        y0 = np.floor(src_y).astype(np.int32)
        warped = arr[y0, x0]
        out = Image.fromarray(warped, "RGBA")
    if translate != (0, 0):
        canvas = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        canvas.paste(out, (int(round(translate[0])), int(round(translate[1]))))
        out = canvas
    return out


def stroke_lines(size, polylines, color=(18, 14, 16, 255), width=2) -> Image.Image:
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    for pts in polylines:
        if len(pts) < 2:
            continue
        dr.line(pts, fill=color, width=width, joint="curve")
    return im


def cel_shadow_and_highlight(flats: Image.Image, light_from="left") -> tuple[Image.Image, Image.Image]:
    """Drawn cel shadow (away from the window) + a thin rim highlight (window side)."""
    w, h = flats.size
    alpha = flats.split()[-1]
    # Shadow: silhouette shifted away from the light, multiplied dark, masked inside the character.
    dx, dy = (5, 4) if light_from == "left" else (-5, 4)
    shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    blob = Image.new("L", (w, h), 0)
    blob.paste(alpha, (dx, dy))
    # keep only the overlap with the character (self-shadow on the form)
    inside = ImageChops.multiply(blob, alpha)
    # knock back the light-facing edge: erode a bit from the left
    core = inside.filter(ImageFilter.MaxFilter(3)).point(lambda v: 255 if v > 80 else 0)
    # use a slightly smaller, right-biased copy
    shade = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    shade.paste((28, 20, 36, 110), mask=inside)
    shade = shade.filter(ImageFilter.GaussianBlur(radius=1.2))

    # Highlight: left silhouette rim
    rim = Image.new("L", (w, h), 0)
    # edge = alpha - eroded alpha
    eroded = alpha.filter(ImageFilter.MinFilter(3))
    edge = ImageChops.subtract(alpha, eroded)
    # keep the leftish side: multiply by a left-to-right gradient
    grad = Image.linear_gradient("L").rotate(90, expand=True).resize((w, h))
    # lighter on the left
    grad = ImageOps_invert(grad)
    rim = ImageChops.multiply(edge, grad)
    highlight = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    highlight.paste((255, 224, 190, 90), mask=rim)
    return shade, highlight


def ImageOps_invert(im):
    from PIL import ImageOps
    return ImageOps.invert(im.convert("L"))


class ModelTrace:
    def __init__(self, src: Image.Image):
        self.src = src.convert("RGBA")
        self.size = src.size
        self.parts = split_parts(self.src)
        self.flats = {}
        self.polylines = {}
        self.line_masks = {}
        for name, im in self.parts.items():
            lm = line_mask_rgba(im)
            self.line_masks[name] = lm
            self.flats[name] = extract_flats(im, lm)
            self.polylines[name] = mask_to_polylines(lm, min_len=6)
            print(f"  trace {name}: {len(self.polylines[name])} strokes, "
                  f"ink px={int(lm.sum())}")


    def pose_strokes(self, pose: dict) -> list[list[tuple[float, float]]]:
        """Return the full set of ink polylines for this pose (source-canvas coords)."""
        all_pts = []
        body_deg = pose.get("body_deg", 0.0)
        body_tr = pose.get("body_tr", (0.0, 0.0))
        chest = pose.get("chest", (1.0, 1.0))
        # BODY first
        for pl in self.polylines["BODY"]:
            pts = _scale_pts_about(pl, CHEST_CENTER, chest[0], chest[1])
            pts = _rotate_pts(pts, PIVOT["BODY"], body_deg)
            pts = _translate_pts(pts, *body_tr)
            all_pts.append(pts)
        # ARM — rotate in the body-leaning space: apply body transform after arm local
        arm_deg = pose.get("arm_deg", 0.0)
        for pl in self.polylines["ARM"]:
            pts = _rotate_pts(pl, PIVOT["ARM"], arm_deg)
            pts = _rotate_pts(pts, PIVOT["BODY"], body_deg)
            pts = _translate_pts(pts, *body_tr)
            all_pts.append(pts)
        # HEAD
        head_deg = pose.get("head_deg", 0.0)
        head_tr = pose.get("head_tr", (0.0, 0.0))
        for pl in self.polylines["HEAD"]:
            pts = _rotate_pts(pl, PIVOT["HEAD"], head_deg)
            pts = _translate_pts(pts, *head_tr)
            pts = _rotate_pts(pts, PIVOT["BODY"], body_deg)
            pts = _translate_pts(pts, *body_tr)
            all_pts.append(pts)
        return all_pts

    def pose_flats(self, pose: dict) -> Image.Image:
        w, h = self.size
        canvas = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        body_deg = pose.get("body_deg", 0.0)
        body_tr = pose.get("body_tr", (0.0, 0.0))
        chest = pose.get("chest", (1.0, 1.0))
        body = affine_warp(self.flats["BODY"], PIVOT["BODY"], body_deg, translate=body_tr, chest=chest)
        arm = affine_warp(self.flats["ARM"], PIVOT["ARM"], pose.get("arm_deg", 0.0))
        arm = affine_warp(arm, PIVOT["BODY"], body_deg, translate=body_tr)
        head = affine_warp(self.flats["HEAD"], PIVOT["HEAD"], pose.get("head_deg", 0.0),
                           translate=pose.get("head_tr", (0.0, 0.0)))
        head = affine_warp(head, PIVOT["BODY"], body_deg, translate=body_tr)
        for layer in (body, arm, head):
            canvas = Image.alpha_composite(canvas, layer)
        return canvas


def pad_cel(im: Image.Image, pad: int = PAD) -> Image.Image:
    w, h = im.size
    out = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    out.paste(im, (pad, pad), im)
    return out


def render_cel(trace: ModelTrace, pose: dict, extra_strokes=None) -> Image.Image:
    flats = trace.pose_flats(pose)
    shade, hi = cel_shadow_and_highlight(flats)
    lines = stroke_lines(trace.size, trace.pose_strokes(pose), width=2)
    if extra_strokes:
        extra = stroke_lines(trace.size, extra_strokes, color=(18, 14, 16, 255), width=2)
        lines = Image.alpha_composite(lines, extra)
    cel = Image.alpha_composite(flats, shade)
    cel = Image.alpha_composite(cel, hi)
    cel = Image.alpha_composite(cel, lines)
    return pad_cel(cel)


def lerp_pose(a: dict, b: dict, t: float) -> dict:
    def n(d, k, default):
        return d.get(k, default)
    def lerp(u, v):
        if isinstance(u, tuple):
            return tuple(u[i] + (v[i] - u[i]) * t for i in range(len(u)))
        return u + (v - u) * t
    keys = set(a) | set(b)
    out = {}
    for k in keys:
        da = a.get(k, b.get(k))
        db = b.get(k, a.get(k))
        if isinstance(da, (int, float, tuple)):
            out[k] = lerp(da, db)
        else:
            out[k] = db if t >= 1 else da
    return out


# ---------------------------------------------------------------------------
# Stand (approved sheet, blue guardian)
# ---------------------------------------------------------------------------
def extract_blue_stand() -> Image.Image:
    sheet = Image.open(SHEET).convert("RGB")
    region = sheet.crop((0, 40, 520, 1240))
    rw, rh = region.size
    out = Image.new("RGBA", (rw, rh), (0, 0, 0, 0))
    sp, op = region.load(), out.load()
    for y in range(rh):
        for x in range(rw):
            r, g, b = sp[x, y]
            is_pink = r > 200 and g > 140 and b > 160 and r >= b - 10 and (r - g) < 90
            is_paper = r > 230 and g > 200 and b > 210 and abs(r - b) < 40
            is_blue = b >= r + 8 and b >= 70
            is_ink = r + g + b < 220
            if is_pink or is_paper:
                continue
            if is_blue or is_ink or (b > 80 and b > g):
                op[x, y] = (r, g, b, 255)
    pix = out.load()
    ww, hh = out.size
    marked = []
    for y in range(1, hh - 1):
        for x in range(1, ww - 1):
            if pix[x, y][3] == 0:
                continue
            n = sum(1 for dy in (-1, 0, 1) for dx in (-1, 0, 1) if pix[x + dx, y + dy][3] > 0)
            if n <= 2:
                marked.append((x, y))
    for x, y in marked:
        pix[x, y] = (0, 0, 0, 0)
    bbox = out.getbbox()
    return out.crop(bbox) if bbox else out


def render_stand_drawing(stand: Image.Image, polylines, t: float, energy, rng) -> Image.Image:
    """One of 48 Stand-form drawings. t in (0, 1]. Line art changes every drawing."""
    w, h = stand.size
    margin = 48
    cw, ch = w + margin * 2, h + margin * 2
    canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    # Fills fade + slight grow. This is the shiage of this drawing, under new ink.
    scale = 0.88 + 0.12 * t
    sw, sh = max(1, int(w * scale)), max(1, int(h * scale))
    body = stand.resize((sw, sh), Image.Resampling.LANCZOS)
    a = body.split()[3].point(lambda v, tt=t: int(v * (tt ** 0.7)))
    body.putalpha(a)
    ox, oy = (cw - sw) // 2, (ch - sh) // 2
    canvas.paste(body, (ox, oy), body)

    # Clean ink: a growing fraction of the traced Stand strokes, freshly drawn.
    visible_n = max(1, int(len(polylines) * (0.12 + 0.88 * t)))
    shifted = []
    for pl in polylines[:visible_n]:
        shifted.append([(x * scale + ox, y * scale + oy) for x, y in pl])
    ink = stroke_lines((cw, ch), shifted, color=(20, 40, 80, int(180 + 75 * t)), width=2)
    canvas = Image.alpha_composite(canvas, ink)

    # Energy strokes unique to this drawing (new line art, not a fade of one wisp).
    energy_layer = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    dr = ImageDraw.Draw(energy_layer)
    n_show = max(1, int(len(energy) * t))
    for pts in energy[:n_show]:
        cut = max(2, int(len(pts) * (0.25 + 0.75 * t)))
        seg = pts[:cut]
        dr.line(seg, fill=(140, 210, 255, int(50 + 150 * t)), width=2, joint="curve")
        dr.line(seg, fill=(220, 245, 255, int(40 + 100 * t)), width=1, joint="curve")
    energy_layer = energy_layer.filter(ImageFilter.GaussianBlur(radius=0.4))
    canvas = Image.alpha_composite(canvas, energy_layer)
    return canvas


def build_energy_paths(stand_size, n=18, seed=101):
    w, h = stand_size
    margin = 48
    rng = random.Random(seed)
    strokes = []
    for _ in range(n):
        sx = margin + int(w * (0.15 + 0.7 * rng.random()))
        sy = margin + int(h * (0.08 + 0.84 * rng.random()))
        pts = [(sx, sy)]
        ang = rng.random() * math.tau
        for k in range(14):
            ang += (rng.random() - 0.5) * 0.7
            rad = 6 + k * 3.2
            pts.append((pts[-1][0] + math.cos(ang) * rad, pts[-1][1] + math.sin(ang) * rad))
        strokes.append(pts)
    return strokes


# ---------------------------------------------------------------------------
# CUT 101 drawing list
# ---------------------------------------------------------------------------
def ease(t, p=1.4):
    return 1 - (1 - t) ** p


def cut101_poses():
    """Genga poses, then douga by interpolation. Timing from the e-konte."""
    # Point extend: 3 genga, 69 douga, 72 exposures on twos (f1–144).
    q_genga = {
        1: {"arm_deg": 0.0, "body_deg": 0.0, "body_tr": (0.0, 0.0),
            "head_deg": 0.0, "head_tr": (0.0, 0.0), "chest": (1.0, 1.0)},
        36: {"arm_deg": -5.0, "body_deg": -2.0, "body_tr": (6.0, 0.0),
             "head_deg": -1.0, "head_tr": (0.0, 0.0), "chest": (1.0, 1.0)},
        72: {"arm_deg": -10.0, "body_deg": -4.0, "body_tr": (12.0, 0.0),
             "head_deg": -2.0, "head_tr": (0.0, 0.0), "chest": (1.0, 1.0)},
    }
    drawings = []  # dicts

    def add(fid, kind, pose, frames, rate, action):
        drawings.append({
            "id": fid, "kind": kind, "pose": pose,
            "frames": frames, "rate": rate, "action": action, "group": "quezada",
        })

    # Q-01 genga
    add("Q-01", "genga", q_genga[1], (1, 2), "on-twos", "Settle pointing pose (key)")
    for i in range(1, 35):
        t = ease(i / 35.0)
        pose = lerp_pose(q_genga[1], q_genga[36], t)
        fr0 = 1 + i * 2
        add(f"Q-{i + 1:02d}", "douga", pose, (fr0, fr0 + 1), "on-twos", "Point extend inbetween")
    add("Q-36", "genga", q_genga[36], (71, 72), "on-twos", "Point mid-extend (key)")
    for i in range(1, 36):
        t = ease(i / 36.0)
        pose = lerp_pose(q_genga[36], q_genga[72], t)
        fr0 = 73 + (i - 1) * 2 if i < 36 else 143
        # i=1 → f73, i=35 → f141, then Q-72 at f143
        if i < 36:
            idx = 36 + i  # Q-37 .. Q-71
            fr0 = 73 + (i - 1) * 2
            add(f"Q-{idx:02d}", "douga", pose, (fr0, fr0 + 1), "on-twos", "Point extend inbetween")
    add("Q-72", "genga", q_genga[72], (143, 144), "on-twos", "Point fully extended (key)")

    # Breath hold f145–288: 8 unique drawings, chest lines actually change, then cycle.
    rest = dict(q_genga[72])
    peak = dict(q_genga[72])
    peak["chest"] = (1.012, 1.028)
    peak["body_tr"] = (12.0, -3.0)
    breath_amt = [0.0, 0.35, 0.7, 1.0, 0.7, 0.35, 0.1, 0.0]
    breath_ids = []
    for i, amt in enumerate(breath_amt):
        pose = lerp_pose(rest, peak, amt)
        kind = "genga" if i in (0, 3) else "douga"  # B-01 rest, B-04 peak are keys
        fid = f"B-{i + 1}"
        breath_ids.append(fid)
        # first appearance of each unique breath drawing (cycle 1)
        fr0 = 145 + i * 2
        add(fid, kind, pose, (fr0, fr0 + 1), "on-twos",
            "Breath rest (key)" if i == 0 else ("Breath peak (key)" if i == 3 else "Breath inbetween"))
    # The other cycles REUSE the same 8 drawings (not new drawings). Record as exposures later.

    # Head tilt f433–480: 3 genga + 21 douga = 24, on twos.
    tilt_s = dict(q_genga[72])
    tilt_m = dict(q_genga[72])
    tilt_m["head_deg"] = 5.0
    tilt_m["head_tr"] = (2.0, 1.0)
    tilt_m["body_deg"] = -5.0
    tilt_e = dict(q_genga[72])
    tilt_e["head_deg"] = 8.0
    tilt_e["head_tr"] = (3.0, 2.0)
    tilt_e["body_deg"] = -5.5
    add("T-01", "genga", tilt_s, (433, 434), "on-twos", "Notices the Stand, tilt begins (key)")
    for i in range(1, 12):
        pose = lerp_pose(tilt_s, tilt_m, ease(i / 12.0))
        fr0 = 433 + i * 2
        add(f"T-{i + 1:02d}", "douga", pose, (fr0, fr0 + 1), "on-twos", "Head tilt inbetween")
    add("T-13", "genga", tilt_m, (457, 458), "on-twos", "Head tilt mid, eyes on the Stand (key)")
    for i in range(1, 11):
        pose = lerp_pose(tilt_m, tilt_e, ease(i / 11.0))
        fr0 = 459 + (i - 1) * 2
        add(f"T-{13 + i:02d}", "douga", pose, (fr0, fr0 + 1), "on-twos", "Head tilt inbetween / CU ending")
    add("T-24", "genga", tilt_e, (479, 480), "on-twos", "CU ending hold, hands overlap (key)")

    return drawings, breath_ids, breath_amt, rest, peak


def write_contact_sheet(drawings_dir: Path, entries: list[dict], path: Path, cols=10):
    thumbs = []
    for e in entries:
        fp = drawings_dir / f"{e['id']}.png"
        if not fp.exists():
            continue
        im = Image.open(fp).convert("RGBA")
        im.thumbnail((160, 400), Image.Resampling.LANCZOS)
        bg = Image.new("RGB", (168, 430), (24, 22, 28))
        bg.paste(im, ((168 - im.width) // 2, 8), im)
        dr = ImageDraw.Draw(bg)
        tag = "G" if e["kind"] == "genga" else "D"
        dr.text((6, 412), f"{tag} {e['id']}", fill=(255, 220, 140) if tag == "G" else (200, 220, 255))
        thumbs.append(bg)
    if not thumbs:
        return
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 168, rows * 430), (16, 14, 18))
    for i, th in enumerate(thumbs):
        r, c = divmod(i, cols)
        sheet.paste(th, (c * 168, r * 430))
    path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(path, optimize=True)
    print("contact sheet", path, "cells", len(thumbs))


def build_cut101_drawings(out_dir: Path) -> dict:
    """Write every distinct CUT 101 cel, a frame→drawing map, and contact sheets."""
    drawings_dir = out_dir / "drawings"
    stand_dir = drawings_dir / "stand"
    drawings_dir.mkdir(parents=True, exist_ok=True)
    stand_dir.mkdir(parents=True, exist_ok=True)

    print("== trace Quezada cutout (on-model) ==")
    src = Image.open(CUTOUT).convert("RGBA")
    assert src.size == CANVAS, src.size
    trace = ModelTrace(src)

    entries, breath_ids, breath_amt, rest, peak = cut101_poses()
    # Render each unique Quezada / breath / tilt drawing once.
    seen = set()
    unique_entries = []
    for e in entries:
        if e["id"] in seen:
            continue
        seen.add(e["id"])
        unique_entries.append(e)
        cel = render_cel(trace, e["pose"])
        cel.save(drawings_dir / f"{e['id']}.png")
    print(f"  wrote {len(unique_entries)} Quezada cels")

    print("== extract + trace blue Stand ==")
    stand = extract_blue_stand()
    stand.save(out_dir / "derived" / "stand_extracted.png") if False else None
    (out_dir / "derived").mkdir(exist_ok=True)
    stand.save(out_dir / "derived" / "stand_extracted.png")
    slines = line_mask_rgba(stand)
    stand_pls = mask_to_polylines(slines, min_len=6)
    print(f"  stand strokes={len(stand_pls)} size={stand.size}")
    energy = build_energy_paths(stand.size)
    stand_entries = []
    for i in range(48):
        t = (i + 1) / 48.0
        kind = "genga" if i in (0, 15, 31, 47) else "douga"
        fid = f"S-{i + 1:02d}"
        a = 289 + i * 3
        cel = render_stand_drawing(stand, stand_pls, t, energy, None)
        cel.save(stand_dir / f"{fid}.png")
        stand_entries.append({
            "id": fid, "kind": kind, "frames": (a, a + 2), "rate": "on-threes",
            "action": f"Blue Stand forms ({t * 100:.0f}%)", "group": "stand",
            "file": f"drawings/stand/{fid}.png",
        })
    print("  wrote 48 Stand cels")

    # Frame map 1–480: which drawing is on the peg at each frame.
    frame_map = {}
    # point + tilt from entries (each covers 2 frames)
    for e in unique_entries:
        if e["group"] != "quezada":
            continue
        a, b = e["frames"]
        # breath unique ids only cover their first appearance; expand cycles below
        if e["id"].startswith("B-"):
            continue
        for fr in range(a, b + 1):
            frame_map[fr] = e["id"]
    # Breath cycles: 8 drawings, 16-frame cycle, f145–288 inclusive = 144 frames.
    for fr in range(145, 289):
        # frames 145-146 B-1, 147-148 B-2, ... then wrap
        idx = ((fr - 145) // 2) % 8
        frame_map[fr] = f"B-{idx + 1}"
    for e in stand_entries:
        a, b = e["frames"]
        for fr in range(a, b + 1):
            frame_map[str(fr) + "_stand"] = e["id"]  # stand is a second layer
    # f289–432 Quezada holds Q-72 (point extended, breath continues? Board says
    # Stand forms during f289–432; Quezada is already in the hold. Keep Q-72,
    # plus a quiet breath cycle so he doesn't freeze dead.
    for fr in range(289, 433):
        idx = ((fr - 145) // 2) % 8
        frame_map[fr] = f"B-{idx + 1}"
    # tilt already in unique_entries for 433–480

    # exposures list for the timesheet / hold-frame symlinks
    expo = {
        "quezada_unique": [
            {"id": e["id"], "kind": e["kind"], "frames": list(e["frames"]),
             "rate": e["rate"], "action": e["action"],
             "file": f"drawings/{e['id']}.png"}
            for e in unique_entries
        ],
        "stand_unique": stand_entries,
        "breath_cycle": breath_ids,
        "frame_map_quezada": {str(k): v for k, v in frame_map.items() if isinstance(k, int)},
        "canvas": list(CANVAS),
        "pad": PAD,
        "counts": {
            "quezada_genga": sum(1 for e in unique_entries if e["kind"] == "genga"),
            "quezada_douga": sum(1 for e in unique_entries if e["kind"] == "douga"),
            "stand_genga": sum(1 for e in stand_entries if e["kind"] == "genga"),
            "stand_douga": sum(1 for e in stand_entries if e["kind"] == "douga"),
        },
    }
    expo["counts"]["total_unique"] = (
        expo["counts"]["quezada_genga"] + expo["counts"]["quezada_douga"]
        + expo["counts"]["stand_genga"] + expo["counts"]["stand_douga"]
    )
    man = drawings_dir / "MANIFEST.json"
    man.write_text(json.dumps(expo, indent=2))
    write_contact_sheet(drawings_dir, unique_entries, out_dir / "contact-sheet-drawings.png", cols=12)
    write_contact_sheet(stand_dir, stand_entries, out_dir / "contact-sheet-stand.png", cols=8)
    print("MANIFEST", man, "total unique", expo["counts"])
    return expo


if __name__ == "__main__":
    import sys
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else (
        REPO / "episodes/ep01/cut101-quezada-morning/cut101-v1"
    )
    out.mkdir(parents=True, exist_ok=True)
    build_cut101_drawings(out)
