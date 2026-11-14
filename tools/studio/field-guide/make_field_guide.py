#!/usr/bin/env python3
"""Generate the 12-field guide overlay for a cut (1920x1080).

The real industry-standard method (FREE-TOOLS.md section 9.1, PLACEMENT-RESEARCH.md):
traditional layout never eyeballed placement. The layout artist worked on a
measured FIELD (12-field / 15-field / 16-field paper), checked sizes against a
field-size graticule, drew a FIELD GUIDE per scene stating exactly how much of
the artwork the camera sees, marked the FIELD SIZE + CENTRE on it, and kept
everything inside the TV CUT-OFF / SAFE AREA. The camera department shot from
those numbers.

This script draws that guide as a transparent PNG overlay at 1920x1080:
- 12-field graticule grid (bold lines 1 field apart; 1 horizontal field = 1/2 inch)
- FRAME (what the camera captures)
- TITLE SAFE (where important action/text goes)
- ACTION SAFE (red line in Blender camera safe areas; EBU default)
- OVERSCAN (extra artwork beyond the frame, so a small move opens no gap)
- Centre cross (0,0) + field numbers on the border.

Usage: python3 make_field_guide.py [FIELD] [WIDTH] [HEIGHT]
  FIELD: 12 (default, TV standard) or 16 (features).
  Writes field-guide-<FIELD>fld-<WIDTH>x<HEIGHT>.png next to this script.

The overlay is composited OVER the layout/BG in Krita/GIMP/Blender as the
placement contract: nothing is placed outside Title Safe, nothing is placed
without its field coordinates written on the layout sheet. Blender does NOT
have a native 12/16-field graticule — the field numbers live in this overlay
and in the layout notes, not as a built-in unit (FREE-TOOLS.md section 9.1).
"""
import sys
from PIL import Image, ImageDraw, ImageFont

DEFAULT_FIELD = 12


def main():
    field = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FIELD
    w = int(sys.argv[2]) if len(sys.argv) > 2 else 1920
    h = int(sys.argv[3]) if len(sys.argv) > 3 else 1080
    # 12-field: the frame is 12 fields wide. Field height follows the aspect.
    fw = w / field            # pixels per field, horizontal
    fh = fw                   # square fields (graticule: bold lines 1" apart)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
        small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
    except OSError:
        font = ImageFont.load_default()
        small = font

    # Overscan: 5% beyond the frame on every side (drawn as the outer edge).
    ox, oy = int(w * 0.05), int(h * 0.05)
    # Frame = the full canvas. Action Safe = 5% inset (EBU default ~5%).
    # Title Safe = 10% inset. (Blender camera safe areas: red = Action Safe,
    # green = Title Safe — same numbers, same job.)
    action = (int(w * 0.05), int(h * 0.05), int(w * 0.95), int(h * 0.95))
    title = (int(w * 0.10), int(h * 0.10), int(w * 0.90), int(h * 0.90))

    # Graticule grid: bold every field, thin every half field.
    for i in range(field + 1):
        x = int(i * fw)
        d.line([(x, 0), (x, h)], fill=(255, 255, 255, 90), width=2)
        d.text((x + 4, 4), str(i), fill=(255, 255, 255, 200), font=small)
    rows = int(h / fh) + 1
    for j in range(rows):
        y = int(j * fh)
        d.line([(0, y), (w, y)], fill=(255, 255, 255, 90), width=2)
        d.text((4, y + 4), str(j), fill=(255, 255, 255, 200), font=small)
    # Half-field thin lines.
    for i in range(field * 2 + 1):
        x = int(i * fw / 2)
        d.line([(x, 0), (x, h)], fill=(255, 255, 255, 28), width=1)

    # Centre cross (0,0) — the field-guide centre.
    cx, cy = w // 2, h // 2
    d.line([(cx - 40, cy), (cx + 40, cy)], fill=(255, 80, 80, 255), width=3)
    d.line([(cx, cy - 40), (cx, cy + 40)], fill=(255, 80, 80, 255), width=3)
    d.text((cx + 48, cy - 14), "0,0", fill=(255, 80, 80, 255), font=font)

    # Action Safe (red) + Title Safe (green) + labels.
    d.rectangle(action, outline=(255, 60, 60, 255), width=3)
    d.text((action[0] + 8, action[1] + 8), "ACTION SAFE", fill=(255, 60, 60, 255), font=font)
    d.rectangle(title, outline=(80, 255, 80, 255), width=3)
    d.text((title[0] + 8, title[1] + 8), "TITLE SAFE", fill=(80, 255, 80, 255), font=font)
    d.text((8, h - 36), f"{field}-FIELD GUIDE  •  1 field = {fw:.0f}px  •  "
           "place nothing outside TITLE SAFE", fill=(255, 255, 255, 220), font=small)

    out = f"field-guide-{field}fld-{w}x{h}.png"
    img.save(out)
    print(f"Wrote {out}: {field}-field grid, {w}x{h}, "
          f"action safe 5%, title safe 10%, centre 0,0.")


if __name__ == "__main__":
    main()
