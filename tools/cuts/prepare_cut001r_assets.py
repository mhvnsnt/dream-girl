#!/usr/bin/env python3
"""Prepare CUT 001R plates, derived blink textures, and stand-in SFX.

All character pixels come from the owner's approved Tammy pieces
(episodes/ep01/cut001r-tammy-puppet/pieces/ + designs/tammy-figure-fullbody-v1.png).
Blink lids are painted from skin sampled on that head — no new face, no kit head
(the pieces-v2 kit head is a different design with hoop earrings and is not used).
Background plates are painted in-repo (plus the restored EP1 cover sunburst).
They are NOT AI_PLATE.
SFX is synthesized (SYNTHESIZED_STAND-IN), not a field recording.
"""
from __future__ import annotations

import math
import wave
import struct
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageChops

REPO = Path(__file__).resolve().parents[2]
PIECES = REPO / "episodes/ep01/cut001r-tammy-puppet/pieces"
COVER_BG = REPO / "designs/layers-ep1-cover/00-background.png"
STICKERS = REPO / "designs"
OUT = REPO / "episodes/ep01/cut001r-tammy-puppet/cut001r-v1"
DERIVED = OUT / "derived"
PLATES = OUT / "plates"
SFX = OUT / "sfx"

# 16:9 with 120% overscan: 1920*1.2 x 1080*1.2
PLATE_W, PLATE_H = 2304, 1296


def _ensure():
    for d in (DERIVED, PLATES, SFX):
        d.mkdir(parents=True, exist_ok=True)


def paint_blink_heads() -> dict[str, Path]:
    """Derive half/closed eye states from tammy-head.png by painting lids
    with skin sampled from her upper-lid area. Does not invent a new face."""
    head = Image.open(PIECES / "tammy-head.png").convert("RGBA")
    # Tight ellipses on the eyeballs only (inside the ink line). Measured
    # from sclera/iris extents on tammy-head.png. No flood fill — lash
    # gaps would leak onto the cheek.
    eyes = [
        (316, 216, 400, 254),  # screen-left
        (448, 222, 518, 262),  # screen-right eyeball
    ]
    # Extra patch for the right eye's lower-inner sclera (ellipse misses the box corner).
    extra = [(438, 238, 474, 266)]
    patch = [head.getpixel((x, y)) for y in range(310, 330) for x in range(360, 390)]
    patch = [c for c in patch if c[3] > 200]
    patch.sort(key=lambda c: c[0] + c[1] + c[2])
    skin = patch[len(patch) // 2]
    color = (skin[0], skin[1], skin[2], 255)
    print("blink lid skin sample", color)

    def is_hair(r, g, b):
        return b > r + 15 and b > g + 5 and b > 60

    def is_skin_like(r, g, b):
        return r > 90 and g > 50 and b > 40 and r >= g - 5 and (r + g + b) > 280 and not is_hair(r, g, b)

    def with_lids(amount: float) -> Image.Image:
        """amount 0=open, 1=closed. Replace eyeball pixels inside a tight ellipse."""
        im = head.copy()
        px = im.load()
        lash = (22, 12, 14, 255)
        # masks of pixels we will cover, for the lash stroke
        cover = Image.new("L", im.size, 0)
        cv = cover.load()
        for (l, t, r, b) in eyes:
            w, h = r - l, b - t
            # build ellipse mask inset 1px so the ink line stays
            em = Image.new("L", im.size, 0)
            ed = ImageDraw.Draw(em)
            ed.ellipse([l + 1, t + 1, r - 1, b - 1], fill=255)
            for (el, et, er, eb) in extra:
                # only add extras that belong to this eye (overlap)
                if el < r and er > l:
                    ed.ellipse([el, et, er, eb], fill=255)
            if amount < 0.95:
                lid_bottom = t + int(h * (0.22 + 0.50 * amount))
                gate = Image.new("L", im.size, 0)
                gd = ImageDraw.Draw(gate)
                gd.rectangle([0, 0, im.size[0], lid_bottom], fill=255)
                bow = max(4, h // 5)
                gd.ellipse([l, lid_bottom - bow, r, lid_bottom + bow], fill=255)
                em = ImageChops.multiply(em, gate)
            em_px = em.load()
            for y in range(t, b + 1):
                for x in range(l, r + 1):
                    if em_px[x, y] < 80:
                        continue
                    r_, g_, b_, a_ = px[x, y]
                    if a_ < 100 or is_hair(r_, g_, b_):
                        continue
                    # leave the ink line
                    if r_ < 35 and g_ < 35 and b_ < 35:
                        continue
                    px[x, y] = color
                    cv[x, y] = 255
        # lash curves on the covered lids
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(ov)
        for (l, t, r, b) in eyes:
            w, h = r - l, b - t
            if amount < 0.95:
                mid = t + int(h * (0.22 + 0.50 * amount))
                width = 2
            else:
                mid = t + int(h * 0.58)
                width = 3
            if amount > 0.12:
                ld.arc([l + 3, mid - max(3, h // 6), r - 3, mid + max(5, h // 5)],
                       0, 180, fill=lash, width=width)
                if amount >= 0.95:
                    ld.line([(r - 5, mid + 1), (r + 1, mid - 3)], fill=lash, width=2)
        # only keep lash pixels on / just under the covered lid
        pad = cover.filter(ImageFilter.MaxFilter(5))
        r_, g_, b_, a_ = ov.split()
        ov.putalpha(ImageChops.multiply(a_, pad))
        return Image.alpha_composite(im, ov)

    paths = {}
    mapping = {
        "head_eyes_open.png": 0.0,
        "head_eyes_half.png": 0.45,
        "head_eyes_closed.png": 1.0,
    }
    # open = original, untouched
    src = PIECES / "tammy-head.png"
    dest = DERIVED / "head_eyes_open.png"
    dest.write_bytes(src.read_bytes())
    paths["open"] = dest
    for name, amt in mapping.items():
        if amt == 0.0:
            continue
        out = DERIVED / name
        with_lids(amt).save(out)
        paths["half" if amt < 1 else "closed"] = out
    return paths


def paint_bg_plates() -> dict[str, Path]:
    """Diary-room plates, 16:9 with 120% overscan, cel-flat anime BG language.

    BG-1 (far): restored cover sunburst as the wall, a window with daylight,
    a simple poster frame. BG-2 (near): plush shelf + ribbon garland, mostly
    transparent so it can parallax in front of the wall.
    No characters. No AI.
    """
    # --- far wall ---
    bg1 = Image.new("RGB", (PLATE_W, PLATE_H), (255, 214, 228))
    sun = Image.open(COVER_BG).convert("RGB")
    # cover the wall, crop/scale to plate
    sun = sun.resize((PLATE_W, int(PLATE_W * sun.height / sun.width)), Image.Resampling.LANCZOS)
    top = (sun.height - PLATE_H) // 3
    sun = sun.crop((0, max(0, top), PLATE_W, max(0, top) + PLATE_H))
    if sun.size != (PLATE_W, PLATE_H):
        canvas = Image.new("RGB", (PLATE_W, PLATE_H), (255, 214, 228))
        canvas.paste(sun, (0, 0))
        sun = canvas
    bg1 = Image.blend(bg1, sun.convert("RGB"), 0.85)
    dr = ImageDraw.Draw(bg1, "RGBA")

    # Window — right side, framed glass with a simple daylight sky (not a photo).
    wx0, wy0, wx1, wy1 = int(PLATE_W * 0.68), int(PLATE_H * 0.08), int(PLATE_W * 0.96), int(PLATE_H * 0.62)
    dr.rounded_rectangle([wx0, wy0, wx1, wy1], radius=8, fill=(255, 236, 220))
    # sky panes (vertical gradient painted per-pane)
    mx = (wx0 + wx1) // 2
    my = (wy0 + wy1) // 2
    panes = [
        (wx0 + 18, wy0 + 18, mx - 6, my - 6),
        (mx + 6, wy0 + 18, wx1 - 18, my - 6),
        (wx0 + 18, my + 6, mx - 6, wy1 - 18),
        (mx + 6, my + 6, wx1 - 18, wy1 - 18),
    ]
    for (a, b, c, d) in panes:
        for y in range(b, d):
            t = (y - (wy0 + 18)) / max(1, (wy1 - 18) - (wy0 + 18))
            col = (
                int(180 + (230 - 180) * t),
                int(210 + (200 - 210) * t),
                int(235 + (170 - 235) * t),
            )
            dr.line([(a, y), (c, y)], fill=col)
    # mullion / frame
    dr.rectangle([mx - 6, wy0 + 18, mx + 6, wy1 - 18], fill=(255, 230, 210))
    dr.rectangle([wx0 + 18, my - 6, wx1 - 18, my + 6], fill=(255, 230, 210))
    dr.rounded_rectangle([wx0, wy0, wx1, wy1], radius=8, outline=(255, 248, 240), width=3)
    # soft light falloff onto the wall left of the window
    light = Image.new("RGBA", (PLATE_W, PLATE_H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(light)
    for i, a in enumerate((30, 20, 12, 6)):
        ld.ellipse([wx0 - 200 - i * 40, wy0 - 40, wx1 + 40, wy1 + 80 + i * 30],
                   fill=(255, 245, 220, a))
    light = light.filter(ImageFilter.GaussianBlur(40))
    bg1 = Image.alpha_composite(bg1.convert("RGBA"), light).convert("RGB")

    # A simple empty poster frame on the wall (left of window, behind the character)
    px0, py0 = int(PLATE_W * 0.08), int(PLATE_H * 0.12)
    px1, py1 = int(PLATE_W * 0.28), int(PLATE_H * 0.48)
    dr = ImageDraw.Draw(bg1)
    dr.rounded_rectangle([px0, py0, px1, py1], radius=6, fill=(255, 200, 214), outline=(255, 255, 255), width=10)
    # floor band (cel-flat, slightly darker than the wall)
    fy = int(PLATE_H * 0.78)
    floor = Image.new("RGBA", (PLATE_W, PLATE_H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(floor)
    fd.rectangle([0, fy, PLATE_W, PLATE_H], fill=(255, 186, 204, 255))
    fd.line([(0, fy), (PLATE_W, fy)], fill=(255, 230, 236, 255), width=3)
    bg1 = Image.alpha_composite(bg1.convert("RGBA"), floor).convert("RGB")

    # faint decorative dots (galaxy-projector "stars" in daylight — very subtle)
    import random
    rng = random.Random(1)
    star = Image.new("RGBA", (PLATE_W, PLATE_H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(star)
    for _ in range(40):
        x, y = rng.randint(int(PLATE_W * 0.3), int(PLATE_W * 0.66)), rng.randint(20, int(PLATE_H * 0.5))
        r = rng.choice((1, 1, 2))
        sd.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rng.randint(28, 70)))
    bg1 = Image.alpha_composite(bg1.convert("RGBA"), star).convert("RGB")
    p1 = PLATES / "bg1-far-wall.png"
    bg1.save(p1)

    # --- near layer: shelf + garland, otherwise transparent ---
    bg2 = Image.new("RGBA", (PLATE_W, PLATE_H), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(bg2)
    # shelf on the left, in the foreground (pushed in so a mid-shot sees it)
    sx0, sy0 = int(PLATE_W * 0.00), int(PLATE_H * 0.62)
    sx1, sy1 = int(PLATE_W * 0.22), int(PLATE_H * 0.70)
    d2.rounded_rectangle([sx0, sy0, sx1, sy1], radius=4, fill=(255, 180, 200, 255))
    d2.rectangle([sx0 + 16, sy1, sx0 + 28, sy1 + 80], fill=(230, 150, 175, 255))
    d2.rectangle([sx1 - 28, sy1, sx1 - 16, sy1 + 80], fill=(230, 150, 175, 255))
    # simple plush silhouettes (no faces, no characters — just shapes)
    # bear-like blob
    d2.ellipse([sx0 + 30, sy0 - 70, sx0 + 110, sy0 + 8], fill=(255, 170, 190, 255))
    d2.ellipse([sx0 + 24, sy0 - 96, sx0 + 58, sy0 - 58], fill=(255, 170, 190, 255))
    d2.ellipse([sx0 + 80, sy0 - 96, sx0 + 114, sy0 - 58], fill=(255, 170, 190, 255))
    # second plush
    d2.ellipse([sx0 + 140, sy0 - 54, sx0 + 220, sy0 + 8], fill=(255, 210, 140, 255))
    # small plant stand on the far right (near-plane, no character)
    rx0, ry0 = int(PLATE_W * 0.86), int(PLATE_H * 0.70)
    d2.rectangle([rx0, ry0, rx0 + 90, ry0 + 14], fill=(230, 150, 175, 255))
    d2.rectangle([rx0 + 38, ry0 + 14, rx0 + 52, ry0 + 90], fill=(210, 130, 160, 255))
    d2.polygon([(rx0 + 10, ry0), (rx0 + 45, ry0 - 110), (rx0 + 80, ry0)], fill=(120, 190, 140, 255))
    d2.polygon([(rx0 + 20, ry0 - 20), (rx0 + 55, ry0 - 150), (rx0 + 70, ry0 - 10)], fill=(90, 170, 120, 255))
    # ribbon garland across the top
    points = []
    for i in range(0, PLATE_W + 1, 48):
        wave = int(18 * math.sin(i / 90.0))
        points.append((i, 36 + wave))
    if len(points) >= 2:
        d2.line(points, fill=(255, 80, 130, 230), width=6)
    # little ribbon tails
    for i in range(80, PLATE_W, 160):
        y = 36 + int(18 * math.sin(i / 90.0))
        d2.polygon([(i, y), (i + 10, y + 28), (i - 4, y + 22)], fill=(255, 90, 140, 230))
    p2 = PLATES / "bg2-near-shelf.png"
    bg2.save(p2)
    return {"bg1": p1, "bg2": p2}


def write_sfx() -> dict[str, Path]:
    """Synthesize a quiet room tone + a soft petal tick + a sparkle chime.

    These are SYNTHESIZED_STAND-IN, not CC0 field recordings. Labeled as such
    in PROVENANCE.md. 48 kHz, 16-bit, mono, 4.00 seconds for the bed.
    """
    rate = 48000
    duration = 4.0
    n = int(rate * duration)

    def write_wav(path: Path, samples: list[float]):
        with wave.open(str(path), "w") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(rate)
            frames = b"".join(
                struct.pack("<h", max(-32767, min(32767, int(s * 32767))))
                for s in samples
            )
            w.writeframes(frames)

    # brown-ish noise, very quiet, for room tone
    rng = __import__("random").Random(7)
    room = []
    acc = 0.0
    for i in range(n):
        acc = 0.97 * acc + (rng.random() * 2 - 1) * 0.03
        # gentle high-cut already from the leaky integrator
        room.append(acc * 0.04)
    p_room = SFX / "room-tone-synthesized.wav"
    write_wav(p_room, room)

    # petal: a short soft low-pass tick at ~1.05 s (beat B start-ish)
    petal = [0.0] * int(rate * 0.5)
    for i in range(len(petal)):
        t = i / rate
        env = math.exp(-t * 18) * (1 if t < 0.25 else 0)
        petal[i] = env * 0.15 * math.sin(2 * math.pi * 420 * t) * math.exp(-t * 8)
    p_petal = SFX / "petal-synthesized.wav"
    write_wav(p_petal, petal)

    # sparkle: quiet high bell at ~3.50 s (f85)
    spark = [0.0] * int(rate * 0.6)
    for i in range(len(spark)):
        t = i / rate
        env = math.exp(-t * 10)
        spark[i] = env * 0.12 * (
            math.sin(2 * math.pi * 1880 * t) * 0.6
            + math.sin(2 * math.pi * 2800 * t) * 0.3
        )
    p_spark = SFX / "sparkle-synthesized.wav"
    write_wav(p_spark, spark)
    return {"room": p_room, "petal": p_petal, "sparkle": p_spark}


def main():
    _ensure()
    heads = paint_blink_heads()
    plates = paint_bg_plates()
    sfx = write_sfx()
    print("derived heads:", {k: str(v) for k, v in heads.items()})
    print("plates:", {k: str(v) for k, v in plates.items()})
    print("sfx:", {k: str(v) for k, v in sfx.items()})


if __name__ == "__main__":
    main()
