#!/usr/bin/env python3
"""Swatch sheets for the AI Poster Pack V1 color-key library.
- One sheet per poster: thumbnail + 12 swatch rows (color block, hex, RGB,
  coverage, region, role).
- One master universe sheet: the 24 universe colors ranked by total coverage.
Reads work/color-keys.json. Own-eyes gate the sheets after generation.
"""
import json, os
from PIL import Image, ImageDraw, ImageFont

WORK = os.path.expanduser("~/workspace/_poster-color-keys-20261114/work")
PACK_DIR = os.path.expanduser("~/workspace/dream-girl/production/backgrounds/textures/posters-v2")
OUT = os.path.join(WORK, "swatches")
os.makedirs(OUT, exist_ok=True)

def font(sz, bold=False):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(path):
            return ImageFont.truetype(path, sz)
    return ImageFont.load_default()

def text_color(rgb):
    # pick black/white text by luminance
    lum = 0.299*rgb[0] + 0.587*rgb[1] + 0.114*rgb[2]
    return (20, 20, 20) if lum > 140 else (245, 245, 245)

def poster_sheet(data, fname):
    p = data["posters"][fname]
    W, H = 1360, 1150
    sheet = Image.new("RGB", (W, H), (24, 24, 28))
    d = ImageDraw.Draw(sheet)
    d.text((20, 14), f"{fname} — {p['show']} / {p['subject']}", font=font(28, True), fill=(255, 255, 255))
    d.text((20, 52), f"distinct colors (>=0.1% coverage): {p['distinct_colors_01pct']}   |   raw unique colors: {p['unique_raw_colors']:,}   |   working palette: 12 clusters (KMeans, seed 42)",
           font=font(18), fill=(200, 200, 210))
    thumb = Image.open(os.path.join(PACK_DIR, fname)).convert("RGB")
    thumb.thumbnail((360, 510), Image.LANCZOS)
    sheet.paste(thumb, (20, 92))
    x0, y0 = 410, 92
    d.text((x0, y0), "COLOR KEYS — ranked by coverage", font=font(20, True), fill=(255, 255, 255))
    y = y0 + 34
    row_h = 72
    for c in p["palette"]:
        rgb = tuple(c["rgb"])
        d.rectangle([x0, y, x0 + 110, y + row_h - 8], fill=rgb)
        d.text((x0 + 6, y + 20), c["hex"], font=font(16, True), fill=text_color(rgb))
        tx = x0 + 124
        d.text((tx, y + 2), f"RGB {rgb[0]}, {rgb[1]}, {rgb[2]}   HSV {c['hsv'][0]}° {c['hsv'][1]}% {c['hsv'][2]}%   {c['name']}",
               font=font(17), fill=(230, 230, 235))
        d.text((tx, y + 26), f"{c['coverage_pct']}% of poster   |   {c['role']}   |   region {c['region']}",
               font=font(17), fill=(180, 180, 190))
        d.text((tx, y + 48), f"centroid {c['centroid_xy_pct'][0]}%, {c['centroid_xy_pct'][1]}%   |   bbox x {c['bbox_xy_pct'][0]}–{c['bbox_xy_pct'][2]}%  y {c['bbox_xy_pct'][1]}–{c['bbox_xy_pct'][3]}%",
               font=font(15), fill=(150, 150, 160))
        y += row_h
    d.text((20, H - 34), "AI Poster Pack V1 (V4 level) — color-key library. Roles are heuristic labels (coverage + border + saturation + centroid); see COLOR-KEYS.md.",
           font=font(14), fill=(140, 140, 150))
    out = os.path.join(OUT, fname.replace(".png", "-swatches.jpg"))
    sheet.save(out, quality=90)
    return out

def master_sheet(data):
    W, H = 1360, 1250
    sheet = Image.new("RGB", (W, H), (24, 24, 28))
    d = ImageDraw.Draw(sheet)
    d.text((20, 14), "UNIVERSE MASTER PALETTE — AI Poster Pack V1 (V4 level)", font=font(28, True), fill=(255, 255, 255))
    d.text((20, 52), "24 universe colors (weighted KMeans over all 408 poster palette colors).",
           font=font(18), fill=(200, 200, 210))
    d.text((20, 76), "Coverage = sum of % coverage across the 34 posters (max 3400).",
           font=font(18), fill=(200, 200, 210))
    y = 112
    row_h = 44
    for i, u in enumerate(data["universe_palette"], 1):
        rgb = tuple(u["rgb"])
        d.rectangle([20, y, 140, y + row_h - 6], fill=rgb)
        d.text((26, y + 10), u["hex"], font=font(16, True), fill=text_color(rgb))
        d.text((154, y + 4), f"#{i:02d}  RGB {rgb[0]}, {rgb[1]}, {rgb[2]}  —  {u['name']}  —  total coverage {u['coverage_total_pct']}%  —  in {u['poster_count']} of 34 posters",
               font=font(17), fill=(230, 230, 235))
        y += row_h
    d.text((20, H - 34), "Use these keys for lighting, atmosphere and color language across the universe. See COLOR-KEYS.md for per-poster keys.",
           font=font(14), fill=(140, 140, 150))
    out = os.path.join(OUT, "master-universe-swatches.jpg")
    sheet.save(out, quality=90)
    return out

def main():
    data = json.load(open(os.path.join(WORK, "color-keys.json")))
    for fname in sorted(data["posters"]):
        print("sheet:", poster_sheet(data, fname))
    print("master:", master_sheet(data))

if __name__ == "__main__":
    main()
