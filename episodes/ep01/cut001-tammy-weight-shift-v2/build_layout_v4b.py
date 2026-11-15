#!/usr/bin/env python3
"""Build layout-16x9.png for cut 001 v2 — with the v4b Tammy cutout (Jay's pick).

Rebuilds the layout board from scratch (PIL) so the staging is exact and reproducible:
  - 1920x1080, show pink bg (242,168,196), floor area below y=950 in (216,140,172),
    floor line at y=949 in (120,60,90).
  - Zones (white 4px borders, white text): BG-WINDOW (110,80,560,420), BG-SHELF
    (600,80,1050,300), MID-DESK (110,700,560,950), FG box (1080,100,1780,1040).
  - Tammy v4b cutout (742x1073) scaled to 850px tall (0.792), placed at (1136,194),
    centered in the FG box — her hair top ~y=210, thighs cross the floor line at y=950
    (medium-shot crop). The tablet + hand + stylus end at x~1706, FULLY inside the
    FG box (right edge 1780) — unlike the old v6 board, where the tablet was cut off
    by the frame's right edge.
  - Labels: top-left board title, FG label above the FG box, camera line bottom-left.
    (PIL default font has no em dash — labels use plain hyphens.)

Run from the repo root (dream-girl-fresh):
  python3 episodes/ep01/cut001-tammy-weight-shift-v2/build_layout_v4b.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))

BG = (242, 168, 196)
FLOOR = (216, 140, 172)
LINE = (120, 60, 90)
WHITE = (255, 255, 255)
DARK = (40, 20, 30)

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)

def main():
    board = Image.new("RGB", (1920, 1080), BG)
    d = ImageDraw.Draw(board)
    # floor area + line
    d.rectangle([0, 950, 1920, 1080], fill=FLOOR)
    d.rectangle([0, 949, 1920, 951], fill=LINE)
    # zones
    def zone(box, title, sub):
        d.rectangle(box, outline=WHITE, width=4)
        d.text((box[0] + 16, box[1] + 18), title, font=font(20), fill=WHITE)
        d.text((box[0] + 16, box[1] + 52), sub, font=font(18), fill=WHITE)
    zone((110, 80, 560, 420), "BG - WINDOW", "night sky, stars")
    zone((600, 80, 1050, 300), "BG - SHELF", "plushies")
    zone((110, 700, 560, 950), "MID - DESK", "tablet, phone, papers")
    # FG box + label
    d.rectangle((1080, 100, 1780, 1040), outline=WHITE, width=4)
    d.text((1080, 55), "FG - TAMMY (settei v4b cutout)", font=font(20), fill=WHITE)
    # Tammy v4b, scaled to 850 tall, centered in the FG box
    tammy = Image.open(os.path.join(ROOT, "designs", "cutout-tammy-v4b.png")).convert("RGBA")
    scale = 850 / tammy.height
    w = int(tammy.width * scale)
    tammy = tammy.resize((w, 850), Image.LANCZOS)
    x = 1080 + (700 - w) // 2
    y = 179  # her hand ends ~y=1029, inside the FG box (bottom 1040); thighs still cross the floor line at y=950
    board.paste(tammy, (x, y), tammy)
    # titles
    d.text((110, 38), "CUT 001 v2 - LAYOUT BOARD (staging + zones, NOT a painted background)",
           font=font(20), fill=DARK)
    d.text((110, 1035), "CAMERA: eye level, locked off | SHOT: medium, head to mid-thigh | 1920x1080, 48 fps",
           font=font(20), fill=DARK)
    out = os.path.join(HERE, "layout-16x9.png")
    board.save(out)
    print("wrote", out)

if __name__ == "__main__":
    main()
